/* =====================================================================
   THE CHESS BLUEPRINT · CHECKOUT SETTINGS
   This is the only file you need to edit. Fill in your Fourthwall details.
   ===================================================================== */
window.CHESS_BLUEPRINT = {
  // Your Fourthwall shop domain, without https://
  // e.g. "the-chess-blueprint.fourthwall.com" (or your custom domain)
  shopDomain: "https://rockefeller-shop.fourthwall.com",

  // Variant ID (a UUID) of your digital product "The Chess Blueprint".
  // Fourthwall admin > Products > open the product: the variant ID is shown there,
  // or leave empty and fill in productSlug + storefrontToken and it will be looked up.
  variantId: "2f8ff47a-8c6c-4574-96aa-0d52d325d2f6",

  // Optional: Storefront API token (starts with "ptkn_").
  // Fourthwall admin > Settings > For Developers > Storefront token.
  // When set, the site creates a cart through the Storefront API before checkout.
  storefrontToken: "",

  // Optional: product slug (the last part of the product URL), used to look up the variant.
  productSlug: "",

  // Optional fallback: a normal link to the product page in your Fourthwall shop.
  // Used only if everything above is missing or fails.
  productUrl: "",

  // Optional: a Fourthwall coupon code applied at checkout (e.g. for a launch promo).
  coupon: "",

  currency: "USD",
  price: 9.99
};
