# AI Usage Report

## Tools Used

I used ChatGPT by OpenAI as an AI coding assistant while developing my Inventory Manager project for CPS 310.

## How AI Was Used

I used ChatGPT to help with formatting but mainly for the text files like README.md, TESTING.md, and AI_USUAGE.md.

I also used ChatGPT for guidance on Git commands, GitHub branches, issues, pull requests, testing, and project documentation.

## Example Prompts

Some representative prompts I used included:

1. "For inventory manager you didn't add save and load"
2. "when i try to run print(inventory) only [] is showing up"
3. "I've created the GitHub search issue, created and pushed feature/inventory-search, and verified both branches. Help me implement search_inventory(inventory) next."

These prompts helped me identify missing functionality, troubleshoot file loading, and implement the search feature.

## Suggestions Accepted

I used ChatGPT's suggestions to help implement the required inventory functions and organize the program.

Some useful suggestions included:

- Using a list of dictionaries to store inventory records.
- Using `split("|")` to read inventory data from the text file.
- Using `save_inventory()` to preserve changes after adding, updating, or removing items.
- Using `.lower()` to support case-insensitive inventory searching.
- Using `.isdecimal()` to validate quantity input.
- Using `enumerate()` to display numbered inventory items.
- Using Git branches and pull requests to develop the inventory search feature separately from the main branch.

## Suggestions Rejected or Modified

During development, ChatGPT initially provided a version of the program without the complete loading and saving functionality. I pointed out that these functions were missing and requested help implementing them.

I also encountered an issue where `load_inventory()` returned an empty list. After troubleshooting, I checked the inventory text file and corrected the problem so that inventory items could load properly.

These situations showed why it was important to review and test AI-generated suggestions instead of assuming they would always work correctly.

## Verification

I ran the program in Visual Studio Code and checked the functionality as I implemented each feature.

I verified that the main menu displayed correctly and that inventory items could be loaded, viewed, added, updated, removed, and searched.

I also tested input validation and checked that changes were saved to `inventory.txt`.

Additional test cases and their recorded results are documented in `TESTING.md`.

## Code Understanding

### load_inventory()

The `load_inventory()` function reads inventory information from `inventory.txt`. It starts with an empty list, opens the file, and reads each line. The `split("|")` method separates the name, category, and quantity. The quantity is converted into an integer, and each item is stored as a dictionary inside the inventory list.

If the file does not exist, the function returns an empty list instead of crashing.

### search_inventory()

The `search_inventory()` function allows users to search for inventory items by entering part or all of an item name.

It uses `.strip()` to remove extra spaces and `.lower()` to compare item names without capitalization affecting the results. A loop checks each inventory item and adds matching items to a separate list.

If matching items are found, they are displayed. Otherwise, the program displays a message explaining that no items matched the search.

## Conclusion

ChatGPT was used as a learning and development resource throughout this project. I reviewed the suggestions, worked through errors, and used testing to check whether the program met the assignment requirements. I remain responsible for understanding and verifying the code included in my submission.