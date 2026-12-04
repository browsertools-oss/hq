const { exec } = require('child_process');

async function setupChromeWebStore() {
  // Code to create Chrome Web Store developer account and fill in details
}

async function setupPolarProduct() {
  // Code to create Polar product with license keys
}

(async () => {
  await setupChromeWebStore();
  await setupPolarProduct();
})().catch(console.error);
