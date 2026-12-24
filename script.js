const menuBtn = document.getElementById("menuBtn");
const nav = document.getElementById("nav");

menuBtn.addEventListener("click", () => {
  nav.classList.toggle("active");
});

nav.querySelectorAll("a").forEach(link => {
  link.addEventListener("click", () => {
    nav.classList.remove("active");
  });
});

document.getElementById("year").textContent =
  new Date().getFullYear();

// Contact form submission
const contactForm = document.getElementById("contactForm");
const formStatus = document.getElementById("formStatus");

// Azure Static Web Apps uses the deployed Azure Function.
// Local Docker continues using the Nginx /api proxy.
const API_BASE_URL = window.location.hostname.endsWith(".azurestaticapps.net")
  ? "https://cloudfolio-api-shana-26-gbf6dwd2frg6fjg3.eastus-01.azurewebsites.net"
  : "";

contactForm.addEventListener("submit", async (event) => {
  event.preventDefault();

  const submitButton = contactForm.querySelector("button");

  const data = {
    name: document.getElementById("name").value.trim(),
    email: document.getElementById("email").value.trim(),
    message: document.getElementById("message").value.trim()
  };

  submitButton.disabled = true;
  submitButton.textContent = "Sending...";
  formStatus.textContent = "";

  try {
    const response = await fetch(
      `${API_BASE_URL}/api/contact`,
      {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify(data)
      }
    );

    const result = await response.json();

    if (!response.ok) {
      throw new Error(result.error || "Unable to send message.");
    }

    formStatus.textContent = "Message sent successfully!";

    setTimeout(() => {
      formStatus.textContent = "";
    }, 5000);

    contactForm.reset();

  } catch (error) {
    formStatus.textContent =
      "Unable to send message. Please try again.";
    console.error(error);

  } finally {
    submitButton.disabled = false;
    submitButton.textContent = "Send Message";
  }
});
