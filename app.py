from flask import Flask, request, jsonify, render_template, send_file
import json
import re
from curl_cffi import requests as tls_requests
from datetime import datetime
from flask_cors import CORS
import os
import shutil
import img2pdf
from PIL import Image
import time
import threading
import io
import urllib.parse

app = Flask(__name__)
app.json.sort_keys = False
CORS(app)

session = tls_requests.Session(
    impersonate="chrome",
    headers={
        "Accept": "application/json, text/plain, */*",
        "Accept-Language": "en-US,en;q=0.9",
        "Referer": "https://nhentai.net/",
    },
)


def extract_svelte_json(html_text, url_prefix=None):
    pattern = r'<script type="application/json" data-sveltekit-fetched data-url="([^"]*)">(.*?)</script>'
    for data_url, raw_json in re.findall(pattern, html_text, re.DOTALL):
        if url_prefix and not data_url.startswith(url_prefix):
            continue
        wrapper = json.loads(raw_json)
        body = json.loads(wrapper.get("body", "{}"))
        if url_prefix or (isinstance(body, dict) and "result" in body):
            return body
    return None


def language_from_tag_ids(tag_ids):
    # v2 tag IDs: 12227 = english, 29963 = chinese, 6346 = japanese
    if 12227 in tag_ids:
        return "english"
    if 29963 in tag_ids:
        return "chinese"
    return "japanese"


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api")
def getmanga():
    manga_id = request.args.get("manga_id")
    if not manga_id:
        return jsonify(error="Missing manga_id parameter"), 400

    nhentai_url = f"https://nhentai.net/g/{manga_id}/"
    response = session.get(nhentai_url)

    if response.status_code == 404:
        return jsonify(error="Not Found"), 404
    if response.status_code == 429:
        return jsonify(error="Too Many Requests"), 429
    if response.status_code != 200:
        return jsonify(error=f"Unexpected Server Error: {response.status_code}"), response.status_code

    gallery_data = extract_svelte_json(response.text, "/api/v2/galleries/")
    if not gallery_data:
        return jsonify(error="SvelteKit data script not found"), 500

    media_id = gallery_data.get("media_id")
    pages = gallery_data.get("pages", [])
    page_urls = [f"https://i.nhentai.net/{page['path']}" for page in pages if page.get("path")]

    tags = gallery_data.get("tags", [])
    title_obj = gallery_data.get("title") or {}
    upload_date = gallery_data.get("upload_date")

    data_payload = {
        "id": gallery_data.get("id"),
        "title": title_obj.get("english") or title_obj.get("pretty") or title_obj.get("japanese"),
        "date": datetime.fromtimestamp(upload_date).strftime("%Y-%m-%d") if upload_date else None,
        "parodies": [tag.get("name") for tag in tags if tag.get("type") == "parody"],
        "characters": [tag.get("name") for tag in tags if tag.get("type") == "character"],
        "groups": [tag.get("name") for tag in tags if tag.get("type") == "group"],
        "categories": [tag.get("name") for tag in tags if tag.get("type") == "category"],
        "language": [tag.get("name") for tag in tags if tag.get("type") == "language"],
        "favorites": gallery_data.get("num_favorites", 0),
        "tags": [tag.get("name") for tag in tags if tag.get("type") == "tag"],
        "artists": [tag.get("name") for tag in tags if tag.get("type") == "artist"],
        "num_pages": gallery_data.get("num_pages", 0),
        "media_id": media_id,
        "page_urls": page_urls,
    }

    recommendations = []
    for item in gallery_data.get("related", []):
        rec_id = item.get("id")
        if rec_id is None:
            continue

        rec_title = item.get("english_title") or item.get("japanese_title") or "Unknown Title"
        thumb_path = item.get("thumbnail")
        thumbnail_url = f"https://t4.nhentai.net/{thumb_path.lstrip('/')}" if thumb_path else None

        recommendations.append({
            "id": int(rec_id),
            "title": rec_title,
            "thumbnail_image": thumbnail_url,
            "language": language_from_tag_ids(item.get("tag_ids", [])),
        })

    data_payload["recommendations"] = recommendations

    cover_path = (gallery_data.get("cover") or {}).get("path")
    if cover_path:
        data_payload["cover_image"] = f"https://t4.nhentai.net/{cover_path.lstrip('/')}"

    return jsonify(data_payload)


@app.route("/api/download")
def download_manga():
    manga_id = request.args.get("manga_id")
    if not manga_id:
        return jsonify(error="Missing manga_id"), 400

    nhentai_url = f"https://nhentai.net/g/{manga_id}/"
    response = session.get(nhentai_url)

    if response.status_code != 200:
        return jsonify(error="Failed to fetch manga data"), response.status_code

    gallery_data = extract_svelte_json(response.text, "/api/v2/galleries/")
    if not gallery_data:
        return jsonify(error="Metadata not found"), 500

    title_obj = gallery_data.get("title") or {}
    raw_title = title_obj.get("english") or title_obj.get("pretty") or title_obj.get("japanese") or str(manga_id)
    safe_title = re.sub(r'[<>:"/\\|?*]', "", raw_title)[:50] or str(manga_id)

    base_dir = os.path.abspath(os.path.dirname(__file__))
    temp_folder = os.path.join(base_dir, f"TEMP_{manga_id}")
    os.makedirs(temp_folder, exist_ok=True)
    pdf_filename = os.path.join(base_dir, f"{manga_id}_{safe_title}.pdf")

    image_paths = []

    for i, page in enumerate(gallery_data.get("pages", []), start=1):
        path = page.get("path")
        if not path:
            continue
        img_url = f"https://i.nhentai.net/{path}"
        filepath = os.path.join(temp_folder, f"{i}.webp")
        try:
            img_response = session.get(img_url)
            if img_response.status_code == 200:
                with open(filepath, "wb") as f:
                    f.write(img_response.content)
            else:
                print(f"Error: Status {img_response.status_code} for {img_url}")
                continue

            jpg_path = os.path.join(temp_folder, f"{i}.jpg")
            with Image.open(filepath) as img:
                if img.mode in ("RGBA", "P", "LA"):
                    img = img.convert("RGB")
                img.save(jpg_path, "JPEG")

            image_paths.append(jpg_path)
        except Exception as e:
            print(f"Error processing page {i}: {e}")
            continue

    if not image_paths:
        shutil.rmtree(temp_folder, ignore_errors=True)
        return jsonify(error="Failed to download any images"), 500

    try:
        with open(pdf_filename, "wb") as f:
            f.write(img2pdf.convert(image_paths))
    except Exception as e:
        shutil.rmtree(temp_folder, ignore_errors=True)
        return jsonify(error=f"PDF generation failed: {str(e)}"), 500

    shutil.rmtree(temp_folder, ignore_errors=True)

    def delete_file():
        time.sleep(2)
        try:
            if os.path.exists(pdf_filename):
                os.remove(pdf_filename)
        except Exception as e:
            print(f"Error: {e}")

    threading.Thread(target=delete_file, daemon=True).start()
    return send_file(pdf_filename, as_attachment=True, download_name=f"{safe_title}.pdf")


@app.route("/api/download_page")
def download_page():
    image_url = request.args.get("url")
    custom_filename = request.args.get("filename")

    if not image_url or "nhentai.net" not in image_url:
        return jsonify(error="Invalid or unauthorized URL"), 400

    if "galleries/" in image_url:
        parts = image_url.split("galleries/")
        if len(parts) > 2:
            image_url = f"{parts[0]}galleries/{parts[-1]}"

    try:
        response = session.get(image_url)
        if response.status_code != 200:
            return jsonify(error=f"Failed to fetch image. Status: {response.status_code}"), response.status_code

        raw_image_data = io.BytesIO(response.content)
        img = Image.open(raw_image_data)

        if img.mode in ("RGBA", "P"):
            img = img.convert("RGB")

        png_buffer = io.BytesIO()
        img.save(png_buffer, format="PNG")
        png_buffer.seek(0)

        if custom_filename:
            safe_filename = re.sub(r'[\\/*?:"<>|]', "", custom_filename)
            if not safe_filename.lower().endswith(".png"):
                safe_filename += ".png"
            final_name = safe_filename
        else:
            original_filename = image_url.split("/")[-1]
            base_name = original_filename.rsplit(".", 1)[0]
            final_name = f"{base_name}.png"

        return send_file(
            png_buffer,
            mimetype="image/png",
            as_attachment=True,
            download_name=final_name,
        )
    except Exception as e:
        return jsonify(error=f"Internal server error: {str(e)}"), 500


@app.route("/api/homepage")
def get_homepage():
    page = request.args.get("page", 1, type=int)
    try:
        url = f"https://nhentai.net/?page={page}"
        response = session.get(url)

        if response.status_code != 200:
            return jsonify(error="Failed to fetch discovery feed"), response.status_code

        body = extract_svelte_json(response.text, "/api/v2/galleries?page=")
        if not body:
            return jsonify(error="SvelteKit data script not found"), 500

        results = []
        for item in body.get("result", [])[:24]:
            thumb = item.get("thumbnail", "")
            cover_url = f"https://t4.nhentai.net/{thumb.lstrip('/')}" if thumb else None

            results.append({
                "id": str(item.get("id")),
                "title": item.get("english_title") or item.get("japanese_title") or "Unknown Title",
                "cover_image": cover_url,
                "language": language_from_tag_ids(item.get("tag_ids", [])),
            })

        return jsonify(results)
    except Exception as e:
        return jsonify(error=f"Internal Server Error: {str(e)}"), 500


@app.route("/api/search")
def search_manga():
    query = request.args.get("q")
    page = request.args.get("page", 1, type=int)

    if not query:
        return jsonify(error="Missing search query"), 400

    encoded_query = urllib.parse.quote_plus(query)
    url = f"https://nhentai.net/search/?q={encoded_query}&page={page}"

    try:
        response = session.get(url)
        if response.status_code != 200:
            return jsonify(error=f"Upstream Error: {response.status_code}"), response.status_code

        body = extract_svelte_json(response.text)
        if not body:
            return jsonify(error="SvelteKit search payload not found"), 500

        results = []
        for item in body.get("result", []):
            thumb = item.get("thumbnail", "")
            cover_url = f"https://t4.nhentai.net/{thumb.lstrip('/')}" if thumb else None

            results.append({
                "id": str(item.get("id")),
                "title": item.get("english_title") or item.get("japanese_title") or "Unknown Title",
                "cover_image": cover_url,
                "language": language_from_tag_ids(item.get("tag_ids", [])),
            })

        return jsonify(results)
    except Exception as e:
        return jsonify(error=f"Search failed: {str(e)}"), 500


if __name__ == "__main__":
    app.run(debug=True)
