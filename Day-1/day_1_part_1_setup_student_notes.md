# Day 1, Part 1: Set Up Python and Visual Studio Code

## What you will learn

In this part, you will prepare your computer for learning Python.

By the end, you should be able to: - Check whether Python is
installed. - Install Python if it is missing. - Install and open Visual
Studio Code (VS Code). - Create a folder for your Python practice. -
Create and run your first Python program.

You do not need any previous programming experience.

------------------------------------------------------------------------

## 1. What do we need?

We will use two main tools.

### Python

Python is the programming language we will learn. We write instructions
in Python, and the computer runs those instructions.

### Visual Studio Code (VS Code)

VS Code is a code editor. It gives us a place to write, save and manage
our Python files.

**Remember:** - Python runs the program. - VS Code is where we write and
manage the program.

VS Code is an editor. Installing VS Code does not automatically mean
Python is installed, so we will check both.

------------------------------------------------------------------------

## 2. Check whether Python is installed

First, open a terminal. A terminal is a place where you type commands
for your computer.

### On Windows

1.  Open the Start menu.
2.  Search for **PowerShell**.
3.  Open Windows PowerShell. You can also use Command Prompt.

Type:

``` powershell
python --version
```

If that does not work, try:

``` powershell
py --version
```

If Python is installed, you should see a version similar to:

``` text
Python 3.x.x
```

The exact version number may be different.

### On Ubuntu

1.  Press `Ctrl + Alt + T` to open Terminal.
2.  Type:

``` bash
python3 --version
```

If Python is installed, you should see a version similar to:

``` text
Python 3.x.x
```

Ubuntu commonly uses the command `python3` to run Python 3 programs.

### What if Python is not installed?

Follow the instructions for your operating system below.

------------------------------------------------------------------------

## 3. Install Python if it is missing

### Option A: Windows

1.  Open the official Python download page:
    https://www.python.org/downloads/
2.  Download the latest stable Python 3 release for Windows.
3.  Open the downloaded installer.
4.  Follow the installation instructions.
5.  If the installer shows an option to add Python to `PATH`, select it.
6.  Complete the installation.
7.  Close and reopen PowerShell.

Check the installation again:

``` powershell
python --version
```

If that command does not work, try:

``` powershell
py --version
```

**What is PATH?**

PATH is a list of locations where Windows looks for programs when you
type a command. Adding Python to PATH makes it easier to run Python from
the terminal.

### Option B: Ubuntu

First, check whether Python 3 is already installed:

``` bash
python3 --version
```

If it is missing, update the package list:

``` bash
sudo apt update
```

Install Python 3:

``` bash
sudo apt install python3
```

For this course, it is also useful to install tools for virtual
environments and package installation:

``` bash
sudo apt install python3-venv python3-pip
```

Check Python:

``` bash
python3 --version
```

Check pip:

``` bash
python3 -m pip --version
```

**What are pip and venv?** - `pip` is Python's package installer. We
will use it later to install additional Python libraries. - `venv` helps
create a separate environment for a Python project, so its installed
packages do not interfere with other projects.

We will learn how to use virtual environments later. You do not need to
create one in this first setup step.

------------------------------------------------------------------------

## 4. Install Visual Studio Code

We will use VS Code to write and organise our Python programs.

Official download page: https://code.visualstudio.com/download

Choose the instructions for your operating system.

### Option A: Install VS Code on Windows

1.  Open the official download page:
    https://code.visualstudio.com/download
2.  Under **Windows**, download the **User Installer** that matches your
    computer.
    -   Most personal Windows computers use x64.
    -   If your computer uses an ARM processor, choose the ARM64 build.
3.  Open the downloaded `.exe` installer.
4.  Follow the installation steps. You can keep the default installation
    options.
5.  If the installer offers options such as adding VS Code to PATH or
    adding **Open with Code** to the context menu, you may select them.
6.  Finish the installation.
7.  Open VS Code from the Start menu.

The User Installer is normally suitable for a personal computer and
usually does not require administrator permission.

### Option B: Install VS Code on Ubuntu

1.  Open the official download page:
    https://code.visualstudio.com/download
2.  Under **Linux**, download the `.deb` package for Debian/Ubuntu.
    -   Choose x64 for most Intel or AMD computers.
    -   Choose ARM64 if your Ubuntu computer uses an ARM64 processor.
3.  Open your Downloads folder.
4.  Find the downloaded VS Code `.deb` file.
5.  Double-click it and open it with Ubuntu's Software Install
    application, if available.
6.  Select **Install** and enter your password if Ubuntu asks for it.
7.  After installation, open VS Code from the Applications menu.

#### Alternative: Install the downloaded package from Terminal

Open Terminal and move to your Downloads folder:

``` bash
cd ~/Downloads
```

Install the downloaded package. Replace the example filename with the
exact filename you downloaded:

``` bash
sudo apt install ./code_<version>_amd64.deb
```

The filename may be different depending on the VS Code version and your
computer's architecture.

After installation, open VS Code from the Applications menu. You can
also try:

``` bash
code
```

If the `code` command is not found, open VS Code from the Applications
menu first.

**Important:** Download VS Code from the official website. Do not
download installers from unknown websites.

------------------------------------------------------------------------

## 5. Open VS Code and prepare your workspace

A workspace is the folder where you keep the files for a project. We
will create one folder for all our Python practice.

### Step 1: Open VS Code

Start Visual Studio Code.

### Step 2: Create a practice folder

Create a folder named:

``` text
python-devops-practice
```

You can create it in your Documents folder or another location that is
easy to find.

### Step 3: Open the folder in VS Code

1.  In VS Code, select **File → Open Folder**.
2.  Find the `python-devops-practice` folder.
3.  Select it and open it.
4.  If VS Code asks whether you trust the folder, choose the option to
    trust it only if it is a folder you created or otherwise trust.

You should now see the folder name in the Explorer panel on the left.

### Step 4: Create your first Python file

1.  In the Explorer panel, select the **New File** icon.
2.  Name the file:

``` text
hello.py
```

The `.py` extension tells us that this is a Python source file.

Your folder should now look like this:

``` text
python-devops-practice/
└── hello.py
```

------------------------------------------------------------------------

## 6. Install the Python extension in VS Code

The Python extension adds useful Python support to VS Code, such as
running and debugging Python code and recognising Python files.

1.  Open VS Code.
2.  Select the Extensions icon on the left, or press `Ctrl + Shift + X`
    on Windows/Linux.
3.  Search for:

``` text
Python
```

4.  Find the extension published by **Microsoft**.
5.  Select **Install**.

You may also see a prompt to select a Python interpreter. If it appears,
choose the Python 3 installation you checked earlier.

If you do not see the prompt, you can select it later:

1.  Open the Command Palette using `Ctrl + Shift + P`.
2.  Search for:

``` text
Python: Select Interpreter
```

3.  Select the Python 3 interpreter installed on your computer.

**What is an interpreter?**

An interpreter is the program that reads and runs Python code. If VS
Code has the correct interpreter selected, it knows which Python
installation to use for your project.

------------------------------------------------------------------------

## 7. Open the VS Code terminal

We can use a terminal directly inside VS Code. This means we can write
code and run it without switching between separate windows.

1.  In VS Code, open the **Terminal** menu.
2.  Select **New Terminal**.

You should see a terminal panel at the bottom of the VS Code window.

You can also use the keyboard shortcut `Ctrl + backtick` (the key
usually below Esc).

Check the Python version from this terminal.

**Windows:**

``` powershell
python --version
```

If needed:

``` powershell
py --version
```

**Ubuntu:**

``` bash
python3 --version
```

------------------------------------------------------------------------

## 8. Write and run your first Python program

Open `hello.py` and write:

``` python
print("Hello, Python!")
```

Save the file.

### Run it from the VS Code terminal

Make sure the terminal is in the `python-devops-practice` folder.

**Windows:**

``` powershell
python hello.py
```

If needed:

``` powershell
py hello.py
```

**Ubuntu:**

``` bash
python3 hello.py
```

You should see:

``` text
Hello, Python!
```

Congratulations! You have created and run your first Python program.

### What did we just do?

-   `hello.py` is the Python file we created.
-   `print()` is a Python function that displays information.
-   `"Hello, Python!"` is the text we asked Python to display.
-   The terminal shows the program's output.

We will learn more about `print()` in the next part.

------------------------------------------------------------------------

## 9. Try changing the program

Change your code to:

``` python
print("Hello, Python!")
print("I am learning Python for DevOps.")
print("This is my first Python program.")
```

Save the file and run it again.

You should see:

``` text
Hello, Python!
I am learning Python for DevOps.
This is my first Python program.
```

Try changing the sentences to your own words.

------------------------------------------------------------------------

## 10. Common setup problems

  -----------------------------------------------------------------------
  Problem                             What to try
  ----------------------------------- -----------------------------------
  `python` is not recognised on       Try `py --version`. If neither
  Windows                             works, check whether Python is
                                      installed and added to PATH. Reopen
                                      the terminal after installation.

  `python3` is not found on Ubuntu    Run `sudo apt update` and install
                                      Python with
                                      `sudo apt install python3`.

  VS Code does not open               Restart the computer if needed,
                                      then try opening VS Code from the
                                      Start menu or Applications menu.

  VS Code cannot find Python          Install the Microsoft Python
                                      extension and select the correct
                                      Python interpreter.

  `hello.py` cannot be found          Check that the terminal is in the
                                      `python-devops-practice` folder and
                                      that the file is named `hello.py`.

  The program does not show the       Save the file before running it
  latest changes                      again.

  The `code` command does not work on Open VS Code from the Applications
  Ubuntu                              menu. The terminal command is
                                      optional.
  -----------------------------------------------------------------------

------------------------------------------------------------------------

## 11. Setup checklist

Before moving to the next part, make sure you can do all of these:

-   [ ] Open a terminal.
-   [ ] Check the installed Python 3 version.
-   [ ] Install Python if it was missing.
-   [ ] Install and open VS Code.
-   [ ] Install the Microsoft Python extension.
-   [ ] Create the `python-devops-practice` folder.
-   [ ] Create a file named `hello.py`.
-   [ ] Open the terminal inside VS Code.
-   [ ] Run the Python file successfully.
-   [ ] Change the message and run it again.

If something does not work, note the exact error message. We can use it
to find the cause.

------------------------------------------------------------------------

## 12. Quick recap

  -----------------------------------------------------------------------
  Tool or term                        Meaning
  ----------------------------------- -----------------------------------
  Python                              The programming language we are
                                      learning

  VS Code                             The editor where we write and
                                      manage code

  Terminal                            A place to type commands

  `.py`                               The file extension used for Python
                                      source files

  Python interpreter                  The program that runs Python code

  PATH                                A list of folders the operating
                                      system checks when looking for
                                      commands

  pip                                 Python's package installer

  venv                                A tool for creating a separate
                                      Python environment for a project
  -----------------------------------------------------------------------

**You are ready for the next part when you can create a Python file,
write a simple instruction, run it and see the output.**

------------------------------------------------------------------------

## Official installation links

-   Python downloads: https://www.python.org/downloads/
-   Visual Studio Code downloads: https://code.visualstudio.com/download
-   VS Code installation guide:
    https://code.visualstudio.com/docs/getstarted/overview
-   VS Code on Linux: https://code.visualstudio.com/docs/setup/linux
-   Python extension for VS Code:
    https://marketplace.visualstudio.com/items?itemName=ms-python.python
