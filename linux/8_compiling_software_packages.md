# Chapter 8: Compiling Software Packages

Compiling software from source code is a common practice in UNIX-like systems. This chapter outlines the steps to download, configure, build, and run software packages from their source code.

## 8.1 Compiling Software Packages

Compiling software involves converting source code written in a programming language into executable binaries. This process typically includes several steps: downloading the source code, extracting it, configuring the build, compiling the code, and running the software.

## 8.2 Downloading Source Code

Source code can be downloaded from various repositories or websites. Common methods include using `wget`, `curl`, or version control systems like `git`.

- **Using wget:**
  - **Command:** `wget <URL>`
    - Example: `wget https://example.com/software.tar.gz`

- **Using git:**
  - **Command:** `git clone <repository-url>`
    - Example: `git clone https://github.com/user/repo.git`

## 8.3 Extracting the Source Code

Once the source code is downloaded, it often comes in a compressed format (e.g., `.tar.gz`, `.zip`). Use appropriate commands to extract the files.

- **For tar.gz files:**
  - **Command:** `tar -xzvf <file.tar.gz>`
    - Example: `tar -xzvf software.tar.gz`

- **For zip files:**
  - **Command:** `unzip <file.zip>`
    - Example: `unzip software.zip`

## 8.4 Configuring the Package

After extraction, navigate to the package directory and run the configuration script, which prepares the build environment and checks for dependencies.

- **Command:** `./configure`
  - Options can be provided to customize the build, such as `--prefix` to specify the installation directory.
  - Example: `./configure --prefix=/usr/local`

## 8.5 Building the Package

Once configured, the next step is to compile the source code into executable binaries using the `make` command.

- **Command:** `make`
  - This command compiles the code based on the Makefile generated during the configuration step.

- To speed up the build process, you can specify the number of jobs to run simultaneously:
  - **Command:** `make -jN`
    - Example: `make -j4` (uses 4 jobs)

## 8.6 Running the Software

After successful compilation, you can run the software. If the software has been installed, it can usually be run from the command line.

- **Command:** `<software_name>`
  - Example: `./my_software` (if not installed) or `my_software` (if installed and in PATH).

## 8.7 Stripping Unnecessary Code

To reduce the size of the binaries and remove debugging symbols, you can use the `strip` command.

- **Command:** `strip <binary_file>`
  - Example: `strip my_software`
  
This command strips the unnecessary information from the compiled binary, making it smaller and more efficient for distribution.

---

## Summary of Key Commands

- **Download Source Code:** `wget <URL>` or `git clone <repository-url>`
- **Extract Source Code:** `tar -xzvf <file.tar.gz>` or `unzip <file.zip>`
- **Configure the Package:** `./configure [options]`
- **Build the Package:** `make` or `make -jN`
- **Run the Software:** `./<software_name>` or `<software_name>`
- **Strip Unnecessary Code:** `strip <binary_file>`