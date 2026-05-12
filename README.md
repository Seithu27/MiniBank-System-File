# MiniBank System (File-based)

This is a Python console application for banking operations. It uses a Text File (`user_data.txt`) to permanently store user information.

## Features
- **Register**: Save new users to the file.
- **Login**: Verify credentials from the file.
- **Transfer**: Transfer balance between users (Read and Update file).
- **Withdraw**: Deduct balance and update the file.
- **Update Info**: Change password and save to the file.

## How it works
The system reads the text file into a dictionary for processing and writes back to the file using `write`, `append`, and `read` operations to ensure data is saved even after the program closes.