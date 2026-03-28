# FILE: 02_scripts/manifest_manager.py
import os
import re
import argparse
from pathlib import Path

def get_project_root():
    """Returns the absolute path to the project root."""
    return Path.home() / "aiui2"

def bundle_specs():
    """Aggregates all markdown files in 01_specs into a single manifest."""
    root = get_project_root()
    specs_dir = root / "01_specs"
    output_file = root / "02_scripts" / "master_context_manifest.md"

    if not specs_dir.exists():
        print(f"Error: {specs_dir} does not exist.")
        return

    print(f"--- [Bundling] Aggregating specs from {specs_dir} ---")
    
    manifest_content = ["# PROJECT CONTEXT MANIFEST\n"]
    spec_files = sorted(specs_dir.glob("*.md"))
    
    for spec in spec_files:
        try:
            content = spec.read_text(encoding='utf-8')
            manifest_content.append(f"## START_FILE: {spec.name}")
            manifest_content.append(content.strip())
            manifest_content.append(f"## END_FILE: {spec.name}\n")
            print(f"  [+] Bundled: {spec.name}")
        except Exception as e:
            print(f"  [!] Failed to bundle {spec.name}: {e}")

    output_file.write_text("\n".join(manifest_content), encoding='utf-8')
    print(f"SUCCESS: Created {output_file}\n")

def split_manifest():
    """Splits the master manifest back into individual files in 01_specs."""
    root = get_project_root()
    manifest_path = root / "02_scripts" / "master_context_manifest.md"
    specs_dir = root / "01_specs"
    
    if not manifest_path.exists():
        print(f"Error: {manifest_path} not found.")
        return

    print(f"--- [Splitting] Distributing manifest to {specs_dir} ---")
    content = manifest_path.read_text(encoding='utf-8')
    
    # Regex to find blocks between START_FILE and END_FILE (Old internal protocol)
    pattern = r"## START_FILE: (.*?)\n(.*?)\n## END_FILE: \1"
    blocks = re.findall(pattern, content, re.DOTALL)
    
    if not blocks:
        print("  [!] No valid file blocks found in manifest.")
        return

    specs_dir.mkdir(parents=True, exist_ok=True)

    for filename, body in blocks:
        try:
            target_path = specs_dir / filename.strip()
            target_path.write_text(body.strip(), encoding='utf-8')
            print(f"  [+] Updated: {filename}")
        except Exception as e:
            print(f"  [!] Failed to write {filename}: {e}")

    print("SUCCESS: Manifest split complete.\n")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Manage AIUI2 Context Manifest")
    parser.add_argument("--split", action="store_true")
    args = parser.parse_args()

    if args.split:
        split_manifest()
    else:
        bundle_specs()