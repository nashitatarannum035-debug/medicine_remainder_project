// demo: browser notification permission
async function enableNotify(){
  if (!("Notification" in window)) return;
  if (Notification.permission === "default") {
    await Notification.requestPermission();
  }
}
enableNotify();