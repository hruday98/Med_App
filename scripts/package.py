#!/usr/bin/env python3

import argparse
import os
import shutil
import subprocess
import sys
from datetime import datetime
from pathlib import Path

# Check Python version
if sys.version_info < (3, 8):
    print("Error: Python 3.8 or higher is required.")
    print("Current version:", sys.version)
    print("Please install a newer version of Python.")
    sys.exit(1)

# Get the project root directory
PROJECT_ROOT = Path(__file__).parent.parent.absolute()
BACKEND_DIR = PROJECT_ROOT / "backend"
MOBILE_DIR = PROJECT_ROOT / "mobile"
INFRASTRUCTURE_DIR = PROJECT_ROOT / "infrastructure"
DOCS_DIR = PROJECT_ROOT / "docs"
SCRIPTS_DIR = PROJECT_ROOT / "scripts"

# Output directory for the packaged project
OUTPUT_DIR = PROJECT_ROOT / "dist"


def run_command(command, cwd=None):
    """Run a shell command and print output."""
    print(f"Running: {' '.join(command)}")
    try:
        process = subprocess.run(
            command,
            cwd=cwd,
            check=True,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
        )
        print(process.stdout)
        return True
    except subprocess.CalledProcessError as e:
        print(f"Error: {e}")
        print(e.stdout)
        return False


def clean_output_dir():
    """Clean the output directory."""
    if OUTPUT_DIR.exists():
        print(f"Cleaning output directory: {OUTPUT_DIR}")
        shutil.rmtree(OUTPUT_DIR)
    
    # Create the output directory
    print(f"Creating output directory: {OUTPUT_DIR}")
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def package_backend():
    """Package the backend code."""
    print("\n=== Packaging backend code ===")
    
    # Create the backend directory in the output directory
    backend_output_dir = OUTPUT_DIR / "backend"
    backend_output_dir.mkdir(parents=True, exist_ok=True)
    
    # Copy the backend code
    print("Copying backend code...")
    
    # Define files and directories to exclude
    exclude = [
        "__pycache__",
        ".pytest_cache",
        "venv",
        ".env",
        ".coverage",
        "htmlcov",
    ]
    
    # Copy the backend files
    for item in BACKEND_DIR.glob("*"):
        if item.name not in exclude:
            if item.is_dir():
                shutil.copytree(
                    item, 
                    backend_output_dir / item.name,
                    ignore=shutil.ignore_patterns(*exclude)
                )
            else:
                shutil.copy2(item, backend_output_dir / item.name)
    
    print(f"Backend code packaged to: {backend_output_dir}")
    return True


def package_mobile():
    """Package the mobile code."""
    print("\n=== Packaging mobile code ===")
    
    # Create the mobile directory in the output directory
    mobile_output_dir = OUTPUT_DIR / "mobile"
    mobile_output_dir.mkdir(parents=True, exist_ok=True)
    
    # Copy the mobile code
    print("Copying mobile code...")
    
    # Define files and directories to exclude
    exclude = [
        ".dart_tool",
        ".flutter-plugins",
        ".flutter-plugins-dependencies",
        ".packages",
        "build",
        ".android",
        ".ios",
        ".web",
    ]
    
    # Copy the mobile files
    for item in MOBILE_DIR.glob("*"):
        if item.name not in exclude:
            if item.is_dir():
                shutil.copytree(
                    item, 
                    mobile_output_dir / item.name,
                    ignore=shutil.ignore_patterns(*exclude)
                )
            else:
                shutil.copy2(item, mobile_output_dir / item.name)
    
    print(f"Mobile code packaged to: {mobile_output_dir}")
    return True


def package_infrastructure():
    """Package the infrastructure code."""
    print("\n=== Packaging infrastructure code ===")
    
    # Create the infrastructure directory in the output directory
    infra_output_dir = OUTPUT_DIR / "infrastructure"
    infra_output_dir.mkdir(parents=True, exist_ok=True)
    
    # Copy the infrastructure code
    print("Copying infrastructure code...")
    
    # Define files and directories to exclude
    exclude = [
        ".env",
    ]
    
    # Copy the infrastructure files
    for item in INFRASTRUCTURE_DIR.glob("*"):
        if item.name not in exclude:
            if item.is_dir():
                shutil.copytree(
                    item, 
                    infra_output_dir / item.name,
                    ignore=shutil.ignore_patterns(*exclude)
                )
            else:
                shutil.copy2(item, infra_output_dir / item.name)
    
    print(f"Infrastructure code packaged to: {infra_output_dir}")
    return True


def package_docs():
    """Package the documentation."""
    print("\n=== Packaging documentation ===")
    
    # Create the docs directory in the output directory
    docs_output_dir = OUTPUT_DIR / "docs"
    docs_output_dir.mkdir(parents=True, exist_ok=True)
    
    # Copy the documentation
    print("Copying documentation...")
    
    # Copy the docs files
    for item in DOCS_DIR.glob("*"):
        if item.is_dir():
            shutil.copytree(item, docs_output_dir / item.name)
        else:
            shutil.copy2(item, docs_output_dir / item.name)
    
    print(f"Documentation packaged to: {docs_output_dir}")
    return True


def package_scripts():
    """Package the scripts."""
    print("\n=== Packaging scripts ===")
    
    # Create the scripts directory in the output directory
    scripts_output_dir = OUTPUT_DIR / "scripts"
    scripts_output_dir.mkdir(parents=True, exist_ok=True)
    
    # Copy the scripts
    print("Copying scripts...")
    
    # Define files to exclude
    exclude = [
        "__pycache__",
        "package.py",  # Don't include this packaging script
    ]
    
    # Copy the scripts files
    for item in SCRIPTS_DIR.glob("*"):
        if item.name not in exclude:
            if item.is_dir():
                shutil.copytree(
                    item, 
                    scripts_output_dir / item.name,
                    ignore=shutil.ignore_patterns(*exclude)
                )
            else:
                shutil.copy2(item, scripts_output_dir / item.name)
    
    print(f"Scripts packaged to: {scripts_output_dir}")
    return True


def copy_root_files():
    """Copy files from the project root."""
    print("\n=== Copying root files ===")
    
    # Define files to copy
    root_files = [
        "README.md",
        ".gitignore",
    ]
    
    # Copy the root files
    for file in root_files:
        file_path = PROJECT_ROOT / file
        if file_path.exists():
            shutil.copy2(file_path, OUTPUT_DIR / file)
            print(f"Copied: {file}")
    
    return True


def create_archive():
    """Create a zip archive of the packaged project."""
    print("\n=== Creating archive ===")
    
    # Get the current date and time for the archive name
    now = datetime.now().strftime("%Y%m%d_%H%M%S")
    archive_name = f"medipulse_{now}"
    
    # Create the archive
    if os.name == "nt":  # Windows
        archive_path = str(PROJECT_ROOT / f"{archive_name}.zip")
        shutil.make_archive(
            base_name=str(PROJECT_ROOT / archive_name),
            format="zip",
            root_dir=str(OUTPUT_DIR),
        )
    else:  # Unix/Linux/Mac
        archive_path = str(PROJECT_ROOT / f"{archive_name}.tar.gz")
        shutil.make_archive(
            base_name=str(PROJECT_ROOT / archive_name),
            format="gztar",
            root_dir=str(OUTPUT_DIR),
        )
    
    print(f"Archive created: {archive_path}")
    return archive_path


def main():
    parser = argparse.ArgumentParser(description="MediPulse packaging script")
    parser.add_argument(
        "--backend", action="store_true", help="Package the backend code"
    )
    parser.add_argument(
        "--mobile", action="store_true", help="Package the mobile code"
    )
    parser.add_argument(
        "--infrastructure", action="store_true", help="Package the infrastructure code"
    )
    parser.add_argument(
        "--docs", action="store_true", help="Package the documentation"
    )
    parser.add_argument(
        "--scripts", action="store_true", help="Package the scripts"
    )
    parser.add_argument(
        "--all", action="store_true", help="Package everything"
    )
    parser.add_argument(
        "--no-archive", action="store_true", help="Don't create an archive"
    )
    
    args = parser.parse_args()
    
    # Clean the output directory
    clean_output_dir()
    
    # Determine what to package
    package_all = args.all or not any([
        args.backend, args.mobile, args.infrastructure, args.docs, args.scripts
    ])
    
    # Package the components
    if package_all or args.backend:
        package_backend()
    
    if package_all or args.mobile:
        package_mobile()
    
    if package_all or args.infrastructure:
        package_infrastructure()
    
    if package_all or args.docs:
        package_docs()
    
    if package_all or args.scripts:
        package_scripts()
    
    # Copy root files
    copy_root_files()
    
    # Create an archive
    if not args.no_archive:
        create_archive()
    
    print("\n=== Packaging complete ===")
    print(f"Packaged project is available at: {OUTPUT_DIR}")


if __name__ == "__main__":
    main()