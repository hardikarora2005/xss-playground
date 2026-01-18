// Intentionally insecure JavaScript for DOM-based XSS demo.

document.addEventListener("DOMContentLoaded", function () {
  var btn = document.getElementById("domButton");
  var input = document.getElementById("domInput");
  var output = document.getElementById("domOutput");

  // 1) Button-click se DOM XSS
  if (btn && input && output) {
    btn.addEventListener("click", function () {
      var value = input.value;

      // ⚠️ INTENTIONALLY VULNERABLE:
      // Yahan user input ko directly innerHTML me daal rahe hain.
      // Agar value me <script> ya <img onerror=...> hua,
      // to browser use execute kar dega.
      if (value && value.trim() !== "") {
        output.innerHTML = value;
      } else {
        output.innerHTML = "<small>Empty input.</small>";
      }
    });
  }

  // 2) URL hash se DOM XSS
  // Example:  http://127.0.0.1:5000/dom#payload=<script>alert(1)</script>
  var hash = window.location.hash; // "#payload=...."

  if (hash && hash.startsWith("#payload=") && output) {
    // "#payload=" ke baad ka part nikal lo
    var payloadEncoded = hash.substring("#payload=".length); // remove "#payload="
    var payload = decodeURIComponent(payloadEncoded);

    // ⚠️ Phir se: direct innerHTML assign -> DOM XSS
    output.innerHTML = payload;
  }
});
 