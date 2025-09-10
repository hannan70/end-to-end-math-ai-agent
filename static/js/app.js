

const widgetIconBtn = document.getElementById("chat-widget-button_section_id");
const chatWidgetInner = document.querySelector(".chat-widget-inner");

widgetIconBtn.addEventListener("click", () => {
  if (chatWidgetInner.style.display === "block") {
    chatWidgetInner.style.display = "none";
  } else {
    chatWidgetInner.style.display = "block";
  }
});
