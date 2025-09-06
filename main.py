import argparse
from awesomeify import awesomeify_message

def main():
	parser = argparse.ArgumentParser(description = "Print a colorful message with an eye-catching pattern.")

	parser.add_argument("message", type = str, help = "The message to display")
	parser.add_argument("rows", type = int, help = "Number of rows for the hash patterns")
	parser.add_argument("--no-colors", action = "store_true", help = "Disable colored hashes")
	parser.add_argument("--hash-symbol", type = str, default = "#", help = "Symbol used for hashes (default: '#')")
	parser.add_argument("--space-symbol", type = str, default = " ", help = "Symbol used for spacing (default: ' ')")

	args = parser.parse_args()

	awesomeify_message(
        message = args.message,
        rows = args.rows,
        use_colors = not args.no_colors,
        hash_symbol = args.hash_symbol,
        space_symbol = args.space_symbol,
    	)

if __name__ == "__main__":
	main()