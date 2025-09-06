from setuptools import setup

setup(
	name = "awesomeify",
	version = "0.1.0",
	py_modules = ["awesomeify", "main"],
	install_requires = ["colorama"],
	entry_points = {
		"console_scripts": [
			"awesomeify = main:main"
		],
	},
	author = "Levi Clement",
	description = "Prints a colorful message with hash patterns in the terminal.",
	long_description = open("README.md").read(),
	long_description_content_type = "text/markdown",
	classifiers = [
		"Programming Language :: Python :: 3",
		"License :: OSI Approved :: MIT License"
	],
)