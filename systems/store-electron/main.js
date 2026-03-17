const { app, BrowserWindow } = require('electron');
const path = require('path');
const fs = require('fs');

const STORE_WEB_URL = process.env.STORE_WEB_URL || 'https://ona-appstore.pages.dev/store.html';

function createWindow() {
  const iconPath = path.join(__dirname, 'public', 'icons', 'org.ona.Store.png');
  const win = new BrowserWindow({
    width: 900,
    height: 700,
    minWidth: 600,
    minHeight: 400,
    webPreferences: {
      nodeIntegration: false,
      contextIsolation: true,
    },
    title: 'ONA Appstore',
    ...(fs.existsSync(iconPath) && { icon: iconPath }),
  });

  const localInRepo = path.join(__dirname, '..', '..', 'public', 'store.html');
  const localBundled = path.join(__dirname, 'public', 'store.html');
  const localPath = fs.existsSync(localInRepo) ? localInRepo : (fs.existsSync(localBundled) ? localBundled : null);
  if (localPath) {
    win.loadFile(localPath);
  } else {
    win.loadURL(STORE_WEB_URL);
  }

  win.on('closed', () => { app.quit(); });
}

app.whenReady().then(createWindow);

app.on('window-all-closed', () => {
  if (process.platform !== 'darwin') app.quit();
});

app.on('activate', () => {
  if (BrowserWindow.getAllWindows().length === 0) createWindow();
});
