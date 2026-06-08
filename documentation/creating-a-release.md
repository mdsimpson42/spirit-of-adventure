# Creating a new release of the game

To create a new release of the game, you can use PyInstaller to create an executable version
of the game that does not require Python or any dependencies to be installed to run.

```bash
pyinstaller --clean --noconfirm main.spec
```

Then, go into the dist folder and zip the executable, along with the 'resources' folder,
which contains the game world files and any other resources required to run the game.
The zip file can then be uploaded as a new release on GitHub.
