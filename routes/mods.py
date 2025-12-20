from flask import Blueprint, render_template, make_response
import modmanager
import markdown2  # more robust for GitHub-flavored Markdown
import re
import os
import base64

mods_bp = Blueprint('mods', __name__)
MODS_DIR = modmanager._get_ovldata_path()

# --- Convert image to Base64 ---
def image_to_base64(mod_id, img_path):
    full_path = os.path.join(MODS_DIR, mod_id, img_path)
    full_path = os.path.normpath(full_path)  # normalize paths
    if not os.path.exists(full_path):
        print(f"Warning: image not found: {full_path}")
        # return 1x1 transparent pixel as placeholder
        return "data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8Xw8AAoMBgWqHJtEAAAAASUVORK5CYII="

    ext = os.path.splitext(full_path)[1].lower()
    mime_type = {
        ".png": "image/png",
        ".jpg": "image/jpeg",
        ".jpeg": "image/jpeg",
        ".gif": "image/gif"
    }.get(ext, "application/octet-stream")

    with open(full_path, "rb") as f:
        encoded = base64.b64encode(f.read()).decode("utf-8")

    return f"data:{mime_type};base64,{encoded}"

# --- Rewrite Markdown image paths to Base64 ---
def rewrite_md_images(md_text, mod_id):
    def repl(match):
        alt_text = match.group(1)
        img_path = match.group(2).strip().replace("\\", "/")
        data_url = image_to_base64(mod_id, img_path)
        return f'![{alt_text}]({data_url})'
    return re.sub(r'!\[(.*?)\]\((.*?)\)', repl, md_text)

# --- List all mods ---
@mods_bp.route("/mods")
def mod_list():
    mods = modmanager.get_mod_list()
    return render_template("mod_list.html", title="Mod Manager", mods=mods)

# --- Single mod page ---
@mods_bp.route("/mods/<mod_id>")
def mod_page(mod_id):
    name, description_md, icon, details, status = modmanager.get_mod_info(mod_id)

    # Rewrite images in Markdown to Base64
    rewritten_md = rewrite_md_images(description_md, mod_id)

    # Convert Markdown to HTML using markdown2 (handles lists reliably)
    description_html = markdown2.markdown(
        rewritten_md,
        extras=[
            "fenced-code-blocks",
            "tables",
            "sane_lists",
            "strike",
            "cuddled-lists"
        ]
    )

    response = make_response(render_template(
        "mod_page.html",
        id=mod_id,
        title="Mod Details",
        name=name,
        description=description_html,
        icon=icon,
        details=details,
        status=status, 
    ))

    response.headers["Cache-Control"] = "no-store, no-cache, must-revalidate, max-age=0"
    response.headers["Pragma"] = "no-cache"
    response.headers["Expires"] = "0"

    return response
