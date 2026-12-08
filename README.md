# GitHub Repository Analyzer

A Python CLI tool that analyzes a GitHub user's public repositories and provides useful insights, including their most-starred repository, most-used programming language, and most recently updated repository.

The tool also saves API responses locally so it can fall back to previously fetched data when the GitHub API is unavailable.

## Features

- **Most Starred Repository:** Finds the repository with the highest number of stars.
- **Most Used Language:** Identifies the programming language used most frequently across the user's repositories.
- **Latest Updated Repository:** Finds the repository that was updated most recently.
- **Local Data Storage:** Saves GitHub API responses in a local JSON file.
- **Offline Fallback:** Uses previously saved data if an API request fails, provided the saved data belongs to the requested user.
- **Verbose Logging:** Supports optional verbose output for debugging.

## Requirements

- Python 3.8+
- GitHub Personal Access Token
- Required Python packages:
  - requests
  - python-dotenv

## Installation

**1. Clone the repository**

```bash
git clone https://github.com/YOUR_USERNAME/github-repo-analyzer.git
```

**2. Navigate to the project directory**

```bash
cd github-repo-analyzer
```

**3. Install dependencies**

```bash
pip install requests python-dotenv
```

**4. Configure your GitHub token**

Create a `.env` file in the root directory:

```env
GIT_TOKEN=your_github_token
```

The token is used to authenticate GitHub API requests.

## Usage

Run the program by providing a GitHub username:

```bash
python main.py torvalds
```

### Enable verbose logging

Use `-v` or `--verbose` to enable detailed debug output:

```bash
python main.py torvalds --verbose
```

Or use the short version:

```bash
python main.py torvalds -v
```

### View available arguments

```bash
python main.py --help
```

## Example Output

```text
------------------------------------------------------------------
 Which is the user's most-starred repo? | Linux
 Which language does the user use most? | C
 Which repo was updated most recently?  | Linux
------------------------------------------------------------------
```

*Output values depend on the GitHub user being analyzed and their current repository data.*

## Data Storage

The program stores fetched user and repository information in:

```text
data/raw.json
```

If a GitHub API request fails, the program attempts to load previously saved data.

For safety, the fallback only works when the saved data belongs to the same GitHub user being requested.

## Logging

The application uses Python's built-in `logging` module.

| Mode | Logging Level |
|---|---|
| Default | WARNING |
| `-v` / `--verbose` | DEBUG |

## Technologies Used

- Python
- GitHub REST API
- Requests
- Argparse
- Logging
- JSON
- Python-dotenv

## Future Improvements

- Add support for filtering repositories.
- Add more repository statistics.
- Improve error handling.
- Add unit tests.
- Support multiple verbosity levels.

## License

This project is open-source. You can add a license of your choice, such as the MIT License.
