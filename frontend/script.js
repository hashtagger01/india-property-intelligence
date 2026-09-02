/**
 * India Property Intelligence - Application Logic
 * ------------------------------------------------
 * Handles: GPS detection, reverse geocoding,
 * form validation, prediction, result display,
 * button progress states, skeleton screens.
 */

(() => {
  "use strict";

  const API_BASE = window.location.origin;
  const $ = sel => document.querySelector(sel);
  const $$ = sel => document.querySelectorAll(sel);

  // ── DOM refs ─────────────────────────────────────────────
  const apiStatus        = $("#api-status");
  const detectBtn        = $("#detect-location-btn");
  const locationInfo     = $("#location-info");
  const locationError    = $("#location-error");
  const locationErrorMsg = $("#location-error-msg");

  const latDisplay      = $("#lat-display");
  const lonDisplay      = $("#lon-display");
  const accuracyDisplay = $("#accuracy-display");
  const localityDisplay = $("#locality-display");
  const cityDisplay     = $("#city-display");
  const stateDisplay    = $("#state-display");
  const postcodeDisplay = $("#postcode-display");

  const propertyForm  = $("#property-form");
  const predictBtn    = $("#predict-btn");
  const formHint      = $("#form-hint");

  const resultSection  = $("#result-section");
  const resultSkeleton = $("#result-skeleton");
  const resultContent  = $("#result-content");

  const priceLakh  = $("#price-lakh");
  const priceUnit  = $("#price-unit");
  const priceCrore = $("#price-crore");
  const priceSqft  = $("#price-sqft");
  const priceInr   = $("#price-inr");

  const resultLocation   = $("#result-location");
  const resultProperty   = $("#result-property");
  const resultModel      = $("#result-model");
  const resultDisclaimer = $("#result-disclaimer");

  // ── State ────────────────────────────────────────────────
  let userLat = null, userLon = null, userAccuracy = null;
  let geoData = null;
  let map = null, marker = null, accuracyCircle = null;

  // ── Button loading helper ────────────────────────────────
  // Stores original HTML in a data attribute, swaps to spinner.
  function setBtnLoading(btn, loading, label = "") {
    if (loading) {
      btn.dataset.html = btn.innerHTML;
      const isDark = btn.classList.contains("btn-accent");
      const cls = isDark ? "btn-spinner" : "btn-spinner btn-spinner--light";
      btn.replaceChildren();
      const spinner = document.createElement("span");
      spinner.className = cls;
      btn.appendChild(spinner);
      btn.appendChild(document.createTextNode(label));
      btn.disabled = true;
    } else {
      if (btn.dataset.html) {
        btn.innerHTML = btn.dataset.html;
        delete btn.dataset.html;
      }
      btn.disabled = false;
    }
  }

  // ── Init ─────────────────────────────────────────────────
  document.addEventListener("DOMContentLoaded", () => {
    initMap();
    checkApiHealth();
    setupRadioCards();
  });

  // ── Map ──────────────────────────────────────────────────
  function initMap() {
    map = L.map("map", {
      center: [20.5937, 78.9629],
      zoom: 5,
      zoomControl: true,
      attributionControl: false,
    });
    L.tileLayer("https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png", {
      maxZoom: 19,
    }).addTo(map);
  }

  function updateMap(lat, lon, accuracy) {
    if (marker) map.removeLayer(marker);
    if (accuracyCircle) map.removeLayer(accuracyCircle);

    marker = L.marker([lat, lon]).addTo(map);

    if (accuracy) {
      accuracyCircle = L.circle([lat, lon], {
        radius: accuracy,
        color: "#34e89a",
        fillColor: "#34e89a",
        fillOpacity: 0.07,
        weight: 1,
      }).addTo(map);
    }

    map.setView([lat, lon], 14, { animate: true });
  }

  // ── API health ───────────────────────────────────────────
  async function checkApiHealth() {
    const statusText = $("#status-text");
    try {
      const res = await fetch(`${API_BASE}/health`, {
        signal: AbortSignal.timeout(5000),
      });
      if (res.ok) {
        apiStatus.classList.add("online");
        apiStatus.classList.remove("offline");
        if (statusText) statusText.textContent = "API online";
      } else throw new Error();
    } catch {
      apiStatus.classList.add("offline");
      apiStatus.classList.remove("online");
      if (statusText) statusText.textContent = "API offline";
    }
  }

  // ── Location detection ───────────────────────────────────
  detectBtn.addEventListener("click", () => {
    if (!navigator.geolocation) {
      showLocationError("Geolocation is not supported by this browser.");
      return;
    }
    setBtnLoading(detectBtn, true, "Detecting location");
    locationError.classList.add("hidden");

    navigator.geolocation.getCurrentPosition(
      onGeoSuccess,
      onGeoError,
      { enableHighAccuracy: true, timeout: 15000, maximumAge: 0 }
    );
  });

  async function onGeoSuccess(position) {
    userLat      = position.coords.latitude;
    userLon      = position.coords.longitude;
    userAccuracy = position.coords.accuracy;

    latDisplay.textContent      = userLat.toFixed(6);
    lonDisplay.textContent      = userLon.toFixed(6);
    accuracyDisplay.textContent = `+/- ${userAccuracy.toFixed(0)} m`;

    updateMap(userLat, userLon, userAccuracy);

    // Reverse geocode
    try {
      const res = await fetch(`${API_BASE}/api/location/reverse`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          latitude:  userLat,
          longitude: userLon,
          accuracy:  userAccuracy,
        }),
      });
      if (res.ok) {
        geoData = await res.json();
        localityDisplay.textContent = geoData.locality || "Unknown";
        cityDisplay.textContent     = geoData.city     || "Unknown";
        stateDisplay.textContent    = geoData.state    || "Unknown";
        postcodeDisplay.textContent = geoData.postcode || "Unknown";
      }
    } catch {
      console.warn("Reverse geocoding unavailable.");
    }

    locationInfo.classList.remove("hidden");
    setBtnLoading(detectBtn, false);
    predictBtn.disabled = false;
    formHint.classList.add("hidden");
  }

  function onGeoError(error) {
    setBtnLoading(detectBtn, false);
    const messages = {
      1: "Location access denied. Allow location permission in browser settings.",
      2: "Location unavailable. Check your device GPS.",
      3: "Location request timed out. Try again.",
    };
    showLocationError(messages[error.code] || "Could not determine location.");
  }

  function showLocationError(msg) {
    locationError.classList.remove("hidden");
    locationErrorMsg.textContent = msg;
  }

  // ── Radio cards ──────────────────────────────────────────
  function setupRadioCards() {
    $$(".radio-card input").forEach(radio => {
      radio.addEventListener("change", () => {
        $$(".radio-card").forEach(c => c.classList.remove("active"));
        radio.closest(".radio-card").classList.add("active");
      });
    });
  }

  // ── Prediction ───────────────────────────────────────────
  propertyForm.addEventListener("submit", async e => {
    e.preventDefault();

    if (userLat === null || userLon === null) {
      showLocationError("Detect your location before predicting.");
      return;
    }

    const bhk        = parseInt($("#bhk").value)        || 2;
    const totalSqft  = parseFloat($("#total_sqft").value);
    const bath       = parseInt($("#bath").value)       || 2;
    const balcony    = parseInt($("#balcony").value)    || 0;
    const availability = $('input[name="availability"]:checked').value;

    if (!totalSqft || totalSqft < 100) {
      alert("Enter a valid area (at least 100 sq. ft.).");
      return;
    }

    // Show result card with skeleton immediately
    resultSection.classList.remove("hidden");
    resultSkeleton.classList.remove("hidden");
    resultContent.classList.add("hidden");
    resultSection.scrollIntoView({ behavior: "smooth", block: "nearest" });

    setBtnLoading(predictBtn, true, "Predicting");

    try {
      const res = await fetch(`${API_BASE}/api/predict`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          latitude:     userLat,
          longitude:    userLon,
          bhk,
          total_sqft:   totalSqft,
          bath,
          balcony,
          availability,
          city:         geoData?.city     || null,
          locality:     geoData?.locality || null,
        }),
      });

      if (!res.ok) {
        const err = await res.json().catch(() => null);
        throw new Error(err?.detail || `Request failed (${res.status})`);
      }

      const data = await res.json();
      displayResult(data);
    } catch (err) {
      resultSkeleton.classList.add("hidden");
      resultSection.classList.add("hidden");
      alert("Prediction failed. Please try again later.");
    } finally {
      setBtnLoading(predictBtn, false);
    }
  });

  // ── Display result with stagger ──────────────────────────
  function displayResult(data) {
    // Populate values
    if (data.predicted_price_lakh >= 100) {
      priceLakh.textContent = data.predicted_price_crore.toFixed(2);
      priceUnit.textContent = "Crore";
    } else {
      priceLakh.textContent = data.predicted_price_lakh.toFixed(1);
      priceUnit.textContent = "Lakh";
    }

    priceCrore.textContent = `Rs. ${data.predicted_price_crore.toFixed(2)} Cr`;
    priceSqft.textContent  = `Rs. ${data.price_per_sqft.toLocaleString("en-IN", { maximumFractionDigits: 0 })}`;
    priceInr.textContent   = `Rs. ${data.predicted_price_inr.toLocaleString("en-IN", { maximumFractionDigits: 0 })}`;

    const loc = data.location || {};
    resultLocation.textContent = [loc.locality, loc.city, loc.state]
      .filter(Boolean).join(", ") || "Location unavailable";
    resultProperty.textContent = data.property_summary || "Property details unavailable";
    resultModel.textContent    = `Predicted with ${data.model_used}`;

    if (data.disclaimer) resultDisclaimer.textContent = data.disclaimer;

    // Swap skeleton for content
    resultSkeleton.classList.add("hidden");
    resultContent.classList.remove("hidden");

    // Apply intentional stagger delay to each animated child
    $$(".result-appear").forEach((el, i) => {
      el.style.animationDelay = `${i * 72}ms`;
      // Re-trigger animation by cloning the class
      el.classList.remove("result-appear");
      void el.offsetWidth; // reflow
      el.classList.add("result-appear");
    });

    resultSection.scrollIntoView({ behavior: "smooth", block: "center" });
  }
})();
