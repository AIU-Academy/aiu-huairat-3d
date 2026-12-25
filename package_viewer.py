"""Package clean Free-Explore 3D Drone Interactive HTML for GitHub Pages (index.html) & offline use.
No reference photos or compare tabs — 100% pure architectural 3D model + Cycles PBR renders."""
from base64 import b64encode
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def b64_file(path: Path) -> str:
    return b64encode(path.read_bytes()).decode("ascii")


def data_uri(path: Path, mime: str) -> str:
    return f"data:{mime};base64,{b64_file(path)}"


def main():
    views = json.loads((ROOT / "views.json").read_text(encoding="utf-8"))
    # Strip reference photo paths completely per user request ("ไม่เอา ภาพอ้างอิง / เทียบภาพ")
    clean_views = [{k: v for k, v in item.items() if k != "ref"} for item in views]

    renders_dir = ROOT / "renders"
    renders_map = {}
    for v in clean_views:
        vid = v["id"]
        wp = renders_dir / f"AIU-HuaiRat-{vid}.webp"
        pp = renders_dir / f"AIU-HuaiRat-{vid}.png"
        if wp.exists():
            renders_map[vid] = data_uri(wp, "image/webp")
        elif pp.exists():
            renders_map[vid] = data_uri(pp, "image/png")
        else:
            raise FileNotFoundError(f"Missing render: {wp}")

    plan_wp = renders_dir / "AIU-HuaiRat-Plan.webp"
    plan_uri = data_uri(plan_wp, "image/webp") if plan_wp.exists() else data_uri(renders_dir / "AIU-HuaiRat-Plan.png", "image/png")
    glb_b64 = b64_file(ROOT / "AIU-HuaiRat.glb")

    template = (ROOT / "viewer_template.html").read_text(encoding="utf-8")
    html = (
        template
        .replace("__VIEWS__", json.dumps(clean_views, ensure_ascii=False))
        .replace("__RENDERS__", json.dumps(renders_map))
        .replace("__PLAN_IMG__", plan_uri)
        .replace("__MODEL__", glb_b64)
    )

    # Primary GitHub Pages entry point: index.html
    out_index = ROOT / "index.html"
    out_index.write_text(html, encoding="utf-8")
    # Also update AIU-HuaiRat-Model.html with the same clean free-explore build
    out_model = ROOT / "AIU-HuaiRat-Model.html"
    out_model.write_text(html, encoding="utf-8")

    # Remove old Viewer with reference photos so it never accidentally gets pushed to public GitHub!
    old_viewer = ROOT / "AIU-HuaiRat-Viewer.html"
    if old_viewer.exists():
        old_viewer.unlink()

    print(f"Created GitHub Pages index.html: {out_index} ({out_index.stat().st_size / 1024 / 1024:.2f} MB)")


if __name__ == "__main__":
    main()
