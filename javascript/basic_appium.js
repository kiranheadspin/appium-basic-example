const wdio = require("webdriverio");

async function main() {
  const udid = process.argv[2];
  const url = process.argv[3];

  if (!udid || !url) {
    console.error("Usage: node basic_appium.js <UDID> <HEADSPIN_URL>");
    process.exit(1);
  }

  const parsed = new URL(url);

  const opts = {
    protocol: parsed.protocol.replace(":", ""),
    hostname: parsed.hostname,
    port: parsed.port ? Number(parsed.port) : 443,
    path: parsed.pathname,

    capabilities: {
      platformName: "Android",

      "appium:deviceName": "HS Device",
      "appium:udid": udid,
      "appium:automationName": "UiAutomator2",

      "appium:appPackage": "com.android.settings",
      "appium:appActivity": "com.android.settings.Settings",

      "appium:headspin:waitForAvailableTimeout": 120,
      "appium:headspin:capture.video": true,

      "appium:newCommandTimeout": 60,
      "appium:autoLaunch": true,
      "appium:noReset": true
    }
  };

  console.log("Connecting with config:", opts);

  const driver = await wdio.remote(opts);

  // 🔥 FIXED — WebdriverIO v8 exposes sessionId directly
  const sessionId = driver.sessionId;
  console.log("Connected to device:", sessionId);

  let status = "Failed launch";

  await driver.activateApp("com.android.settings");
  await driver.pause(3000);

  let connections;
  try {
    connections = await driver.$(`android=new UiSelector().text("Connections")`);
    await connections.waitForDisplayed({ timeout: 15000 });
  } catch {
    connections = await driver.$(
      `android=new UiSelector().textContains("Network")`
    );
    await connections.waitForDisplayed({ timeout: 15000 });
  }

  await connections.click();
  status = "Failed open connections";

  const wifi = await driver.$('~Wi-Fi');
  await wifi.waitForDisplayed({ timeout: 15000 });
  await wifi.click();
  await driver.pause(1500);

  await wifi.click();
  await driver.pause(1500);

  await wifi.click();
  await driver.pause(1500);

  status = "Passed";
  console.log("Test completed");

  await driver.execute("headspin:quitSession", { status });
  await driver.deleteSession();
}

main();
