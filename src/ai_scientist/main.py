import uvicorn
import argparse
import sys

def run_server(host: str = "0.0.0.0", port: int = 8000):
    uvicorn.run("ai_scientist.api.main:app", host=host, port=port, reload=True)

def main():
    parser = argparse.ArgumentParser(description="AI Scientist")
    subparsers = parser.add_subparsers(dest="command")
    
    server_parser = subparsers.add_parser("server", help="Run API server")
    server_parser.add_argument("--host", default="0.0.0.0")
    server_parser.add_argument("--port", type=int, default=8000)
    
    cli_parser = subparsers.add_parser("cli", help="Run CLI")
    cli_parser.add_argument("args", nargs="*")
    
    args = parser.parse_args()
    
    if args.command == "server":
        run_server(args.host, args.port)
    elif args.command == "cli":
        from .cli.main import main as cli_main
        sys.argv = ["ai-scientist"] + args.args
        cli_main()
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
