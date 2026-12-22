/* Kasse umschalten: "payhip" (alt) oder "stripe" (neu, eigene Kasse mit geschütztem Download).
   Auf "stripe" stellen, sobald alle Produktdateien in der privaten Ablage liegen.
   Zum Testen: shop.html?kasse=stripe */
var KASSE = "payhip";
(function(){
  var p = new URLSearchParams(location.search).get("kasse");
  if (p === "stripe" || p === "payhip") { KASSE = p; try{sessionStorage.setItem("kasse",p);}catch(e){} }
  else { try{ var s=sessionStorage.getItem("kasse"); if(s) KASSE=s; }catch(e){} }
  if (KASSE !== "stripe") return;
  document.querySelectorAll("[data-stripe]").forEach(function(a){ a.href = a.dataset.stripe; });
  document.querySelectorAll("[data-preis-stripe]").forEach(function(el){ el.textContent = el.dataset.preisStripe; });
})();
