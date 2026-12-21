// แสดงชื่อผู้ใช้และปุ่ม Log Out บน navbar เมื่อ login (demo) อยู่
(function () {
  var who = document.getElementById("navWho");
  var logout = document.getElementById("navLogout");

  function render() {
    var loggedIn = localStorage.getItem("ffp_auth") === "1";
    who.hidden = logout.hidden = !loggedIn;
    who.textContent = loggedIn
      ? "Logged in as " + (localStorage.getItem("ffp_user") || "Staff")
      : "";
  }

  logout.addEventListener("click", function () {
    localStorage.removeItem("ffp_auth");
    localStorage.removeItem("ffp_user");
    window.location.href = logout.dataset.loginUrl;
  });

  document.addEventListener("ffp:auth-changed", render);
  render();
})();
