async function tlPollNotifications(){
  try{
    const res = await fetch("/notifications/poll/", {headers: {"X-Requested-With":"fetch"}});
    if(!res.ok) return;
    const data = await res.json();
    const badge = document.getElementById("tlNotifBadge");
    const list = document.getElementById("tlNotifList");
    if(badge){
      const n = data.unread_count || 0;
      badge.textContent = n > 0 ? String(n) : "";
      badge.style.display = n > 0 ? "inline-block" : "none";
    }
    if(list){
      list.innerHTML = "";
      (data.latest || []).forEach((n) => {
        const a = document.createElement("a");
        a.className = "dropdown-item";
        a.href = n.link || "#";
        const unreadIndicator = n.is_read ? "" : '<span class="me-2" style="color: var(--tl-green);">●</span>';
        a.innerHTML = `<div class="small ${n.is_read ? "tl-muted" : ""}"><div>${unreadIndicator}<strong>${escapeHtml(n.title)}</strong></div><div>${escapeHtml(n.body || "")}</div></div>`;
        a.addEventListener("click", () => {
          fetch(`/notifications/${n.id}/read/`, {method:"POST", headers: {"X-CSRFToken": getCookie("csrftoken")}});
        });
        list.appendChild(a);
      });
      if((data.latest || []).length === 0){
        const div = document.createElement("div");
        div.className = "dropdown-item tl-muted";
        div.textContent = "No notifications yet.";
        list.appendChild(div);
      }
    }
  }catch(e){
    // ignore
  }
}

function getCookie(name) {
  const value = `; ${document.cookie}`;
  const parts = value.split(`; ${name}=`);
  if (parts.length === 2) return parts.pop().split(';').shift();
  return "";
}

function escapeHtml(unsafe) {
  return String(unsafe)
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;")
    .replaceAll("'", "&#039;");
}

document.addEventListener("DOMContentLoaded", () => {
  const el = document.getElementById("tlNotifList");
  if(!el) return;
  tlPollNotifications();
  setInterval(tlPollNotifications, 10000);
});

