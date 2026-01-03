# Easy Collection Tool

A Blender addon that provides quick keyboard shortcuts for managing collection visibility in your scenes. Switch between collections effortlessly using number keys with modifier combinations.

## Features

- **Quick Collection Switching**: Use number keys (1-9, 0) to instantly switch between your top-level collections
- **Two Visibility Modes**:
  - **Exclusive** (No modifier): Hide all other collections and show only the selected one
  - **Toggle** (Shift + number): Toggle the visibility of a collection without affecting others
- **Active Collection Tracking**: Automatically sets the clicked collection as active in the Outliner

## Installation

1. Download the addon files or clone this repository
2. In Blender, go to **Edit > Preferences > Add-ons**
3. Click **Install** and select the `easycollection.py` file
4. Enable the addon by checking the checkbox next to "Mag's Easy Collection Tool"

## Usage

### Keyboard Shortcuts

| Key | Action | Result |
|-----|--------|--------|
| `1`-`9`, `0` | Press | Show only the collection at that index (exclusive mode) |
| `Shift` + `1`-`9`, `0` | Press | Toggle visibility of the collection |

### Examples

- **Press `1`**: Hide all collections except collection 1
- **Press `Shift + 2`**: Toggle visibility of collection 2 (if hidden, show it; if visible, hide it)

## Requirements

- Blender 5.0.0 or later

## Author

Created by Gemini (Mag's Easy Collection Tool)

## License

Please refer to the LICENSE file for usage terms.

## Support

For issues, feature requests, or contributions, please open an issue or submit a pull request on GitHub.

## Version

Current version: 1.1.0
