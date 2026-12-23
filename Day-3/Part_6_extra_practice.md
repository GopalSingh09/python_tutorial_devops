# Part 6: Extra Practice

Try these tasks without copying the example solution.

## Exercise 1: File checker

Write a program that:
1. Asks the user for a file or folder path.
2. Checks whether the path exists.
3. Prints whether it is a file or a folder.

Hint: Use `Path.exists()`, `Path.is_file()` and `Path.is_dir()`.

## Exercise 2: Simple notes file

Write a program that:
1. Creates a file named `notes.txt`.
2. Writes three lines into it.
3. Reads and prints the content.
4. Adds one more line without deleting the existing content.

Hint: Use `"w"` first and `"a"` afterwards.

## Exercise 3: Folder listing

Write a program that:
1. Lists all items in the current folder.
2. Prints file names separately from folder names.

Hint: Use `Path.cwd()` and `iterdir()`.

## Exercise 4: Backup a file

Write a program that:
1. Checks whether `important.txt` exists.
2. Copies it to `important_backup.txt`.
3. Prints a message if the source file is missing.

Hint: Use `shutil.copy2()`.

## Exercise 5: Environment settings

Write a program that reads:
- `APP_ENV`, with a default of `development`.
- `LOG_LEVEL`, with a default of `INFO`.

Print both values.

---

# Module 3 Recap

In this module, you learned:

- A file path tells the computer where a file or folder is located.
- An absolute path gives the full location.
- A relative path is based on the current working directory.
- `pathlib` helps build and manage paths across operating systems.
- `open()` and `Path.open()` can read and write files.
- `"r"` reads, `"w"` writes or replaces content, and `"a"` appends content.
- `with` automatically closes a file after the block finishes.
- `exists()`, `is_file()` and `is_dir()` check paths.
- `mkdir()` creates folders.
- `iterdir()` lists folder contents.
- `rename()` renames or moves a path.
- `unlink()` removes a file.
- `shutil` can copy files and folders.
- Permissions control whether a program can access a path.
- Environment variables provide settings to a running program.
- `os.getenv()` can read an environment variable and provide a default value.

## Final readiness checklist

You are ready to move to the next module when you can do the following without copying the examples:

- [ ] Explain the difference between an absolute path and a relative path.
- [ ] Find the current working directory.
- [ ] Build a file path using `pathlib`.
- [ ] Read a text file.
- [ ] Create and write to a text file.
- [ ] Append content without deleting existing content.
- [ ] Explain why `with open(...)` is useful.
- [ ] Check whether a path exists and whether it is a file or folder.
- [ ] List the contents of a folder.
- [ ] Create a folder.
- [ ] Rename, remove and copy files carefully.
- [ ] Explain what a permission error means.
- [ ] Read an environment variable and use a default value when it is missing.
- [ ] Create a report containing only `ERROR` lines from a log file.

**Next module:** Running Commands and Building CLI Scripts.
