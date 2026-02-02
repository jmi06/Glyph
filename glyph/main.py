from .parser import GlyphParser
import argparse
import os
from importlib import resources
import configparser

def main():
    base_path = os.path.dirname(os.path.abspath(__file__))
    config = configparser.ConfigParser()
        
    try:
        default_conf_path = resources.files("glyph.config").joinpath("glyph.ini")
        config.read(default_conf_path)
    except Exception:
        print("Warning: Could not load internal default config.")

    if os.path.exists("glyph/config/glyph.ini"):
        config.read("glyph/config/glyph.ini")

    local_config_path = os.path.join(base_path, "config", "glyph.ini")

    if os.path.exists(local_config_path):
        config.read(local_config_path)

    css_filename = config.get('defaults', 'css_file', fallback='default.css')
        
    parser = argparse.ArgumentParser(description="A simple, fast, TeX inspired markup language")
    parser.add_argument("-c", "--convert", type=str, help="convert a file", required=True)
    parser.add_argument("-o", "--output", type=str, help="file name", required=True)

    
    args = parser.parse_args()


    if args.convert:


        if os.path.exists(args.convert):
            parser = GlyphParser()
            elements = parser.parse_file(args.convert)
            css_content = load_css(css_filename, base_path)

            with open(args.output, 'w') as f:
                f.write(f"<style>\n{css_content}\n</style>\n")

                for i in elements:
                    f.write(f"{i}\n")
        else:
            print("ERROR: {args.convert} not found")

def load_css(css_filename, base_path):

    if os.path.exists(css_filename):
        with open(css_filename, 'r') as f:
            return f.read()
    
    config_folder_css = os.path.join(base_path, "config", css_filename)
    if os.path.exists(config_folder_css):
            with open(config_folder_css, 'r') as f:
                return f.read()
    try:
        return resources.files("glyph.config").joinpath(css_filename).read_text()
    except Exception:
        print(f"Warning: CSS file '{css_filename}' not found locally or in package.")
        return ""


if __name__ == "__main__":
    main()