let warningCount = 0;

// ===============================
// TAB SWITCH DETECTION
// ===============================

document.addEventListener("visibilitychange", function () {
  if (document.hidden) {
    warningCount++;

    alert("WARNING: Tab Switching Detected!");

    document.getElementById("warningBox").innerHTML =
      "Warnings: " + warningCount;

    if (warningCount >= 3) {
      alert("Interview Terminated!");

      window.location.href = "/";
    }
  }
});

// ===============================
// FULLSCREEN DETECTION
// ===============================

document.addEventListener("fullscreenchange", () => {
  if (!document.fullscreenElement) {
    alert("WARNING: Fullscreen Exit Detected!");
  }
});

// ===============================
// BLOCK RIGHT CLICK
// ===============================

document.addEventListener("contextmenu", function (e) {
  e.preventDefault();
});

// ===============================
// BLOCK INSPECT
// ===============================

document.onkeydown = function (e) {
  if (e.keyCode == 123) {
    return false;
  }

  if (e.ctrlKey && e.shiftKey && e.keyCode == "I".charCodeAt(0)) {
    return false;
  }
};

// ===============================
// START FULLSCREEN
// ===============================

window.onload = function () {
  document.documentElement.requestFullscreen();
};

// ===============================
// START CAMERA
// ===============================

async function startCamera() {
  const video = document.getElementById("camera");

  const stream = await navigator.mediaDevices.getUserMedia({
    video: true,
    audio: true,
  });

  video.srcObject = stream;
}

startCamera();
