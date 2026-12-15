import argparse

def main():
    parser = argparse.ArgumentParser(description="Herramienta Pyrecon")
    parser.add_argument("-u", help="URL target", type=str, required=True)
    args = parser.parse_args()

    url = args.u
    print(f"analizando url: {url}")

if __name__ == "__main__":
    
    main()


