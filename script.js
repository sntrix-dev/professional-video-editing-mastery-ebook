// Google Translate functionality
function googleTranslateElementInit() {
  new google.translate.TranslateElement(
    {
      pageLanguage: "en",
      includedLanguages:
        "hi,bn,ta,te,gu,mr,kn,ml,pa,ur,ne,si,zh,es,fr,de,ja,ko,pt,ru,ar,th,vi,id,ms",
      layout: google.translate.TranslateElement.InlineLayout.SIMPLE,
      autoDisplay: false,
      gaTrack: true,
      gaId: "UA-XXXXXXX-X",
    },
    "google_translate_element"
  );
}

// Add translate widget to page
function addTranslateWidget() {
  // Create translate widget container
  const translateWidget = document.createElement("div");
  translateWidget.className = "translate-widget";
  translateWidget.id = "google_translate_element";
  document.body.appendChild(translateWidget);

  // Load Google Translate script
  const script = document.createElement("script");
  script.type = "text/javascript";
  script.src =
    "//translate.google.com/translate_a/element.js?cb=googleTranslateElementInit";
  document.head.appendChild(script);
}

// Initialize translate widget on page load
function initTranslate() {
  // Add translate widget
  addTranslateWidget();

  // Store user's language preference
  const savedLanguage = localStorage.getItem("preferredLanguage");
  if (savedLanguage && savedLanguage !== "en") {
    // Apply saved language after a short delay to ensure Google Translate is loaded
    setTimeout(() => {
      const selectElement = document.querySelector(".goog-te-combo");
      if (selectElement) {
        selectElement.value = savedLanguage;
        selectElement.dispatchEvent(new Event("change"));
      }
    }, 1500);
  }

  // Save language preference when changed
  document.addEventListener("change", function (e) {
    if (e.target.classList.contains("goog-te-combo")) {
      localStorage.setItem("preferredLanguage", e.target.value);
    }
  });
}

// Popular Indian languages for quick access
const popularLanguages = {
  en: "English",
  hi: "हिंदी (Hindi)",
  bn: "বাংলা (Bengali)",
  ta: "তমিझ் (Tamil)",
  te: "తెలుగు (Telugu)",
  gu: "ગુજરાતી (Gujarati)",
  mr: "मराठी (Marathi)",
  kn: "ಕನ್ನಡ (Kannada)",
  ml: "മലയാളം (Malayalam)",
  pa: "ਪੰਜਾਬੀ (Punjabi)",
  ur: "اردو (Urdu)",
};

// Show translation notice for first-time visitors
function showTranslationNotice() {
  const hasSeenNotice = localStorage.getItem("hasSeenTranslationNotice");

  if (!hasSeenNotice) {
    setTimeout(() => {
      const notice = document.createElement("div");
      notice.className = "translation-notice";
      notice.innerHTML = `
        <button class="close-btn" onclick="this.parentElement.remove(); localStorage.setItem('hasSeenTranslationNotice', 'true');">×</button>
        <strong>🌐 Multi-language Support!</strong><br>
        This ebook can be translated into 25+ languages including Hindi, Tamil, Bengali, and more. Look for the language selector (🌐) in the top-right corner!
        <br>
        <button onclick="this.parentElement.remove(); localStorage.setItem('hasSeenTranslationNotice', 'true');">Got it!</button>
        <button onclick="this.parentElement.remove(); localStorage.setItem('hasSeenTranslationNotice', 'true'); document.querySelector('.goog-te-combo')?.focus();">Show me</button>
      `;

      document.body.appendChild(notice);

      // Show the notice
      setTimeout(() => {
        notice.classList.add("show");
      }, 500);

      // Auto-hide after 10 seconds
      setTimeout(() => {
        if (notice.parentElement) {
          notice.classList.remove("show");
          setTimeout(() => {
            notice.remove();
            localStorage.setItem("hasSeenTranslationNotice", "true");
          }, 300);
        }
      }, 10000);
    }, 2000);
  }
}

// Scroll to top functionality
document.addEventListener("DOMContentLoaded", function () {
  // Initialize translation feature
  initTranslate();
  showTranslationNotice();

  // Create scroll to top button
  const scrollButton = document.createElement("button");
  scrollButton.innerHTML = "↑";
  scrollButton.className = "scroll-to-top";
  scrollButton.setAttribute("aria-label", "Scroll to top");
  scrollButton.title = "Scroll to top";
  document.body.appendChild(scrollButton);

  // Show/hide button based on scroll position
  window.addEventListener("scroll", function () {
    if (window.pageYOffset > 300) {
      scrollButton.classList.add("visible");
    } else {
      scrollButton.classList.remove("visible");
    }
  });

  // Scroll to top when clicked
  scrollButton.addEventListener("click", function () {
    window.scrollTo({
      top: 0,
      behavior: "smooth",
    });
  });

  // Add keyboard navigation
  document.addEventListener("keydown", function (e) {
    // Alt + T to scroll to top
    if (e.altKey && e.key === "t") {
      e.preventDefault();
      window.scrollTo({
        top: 0,
        behavior: "smooth",
      });
    }

    // Alt + H to go to homepage
    if (e.altKey && e.key === "h") {
      e.preventDefault();
      window.location.href = "index.html";
    }

    // Alt + L to focus language selector
    if (e.altKey && e.key === "l") {
      e.preventDefault();
      const selectElement = document.querySelector(".goog-te-combo");
      if (selectElement) {
        selectElement.focus();
      }
    }
  });

  // Add smooth scrolling to all internal links
  document.querySelectorAll('a[href^="#"]').forEach((anchor) => {
    anchor.addEventListener("click", function (e) {
      e.preventDefault();
      const target = document.querySelector(this.getAttribute("href"));
      if (target) {
        target.scrollIntoView({
          behavior: "smooth",
        });
      }
    });
  });
});
