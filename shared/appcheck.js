/* Firebase App Check with reCAPTCHA Enterprise, the same file in the four atlases. (c) Prof. Hesham N. Mustafa
   It only marks the requests that come from the real site. Blocking the others ("Enforce") is a separate step in the Firebase console.
   The key below is public, like the other values of firebase-config.js. */
const SITE_KEY = '6LdXdVEuAAAAAADlDiCP3gQQD7WsZhkt9vnAIm2a';
/* Loads the library first and returns a function to call directly after initializeApp, before any other Firebase service is used.
   If the library cannot load, the atlas works as before. */
export async function appCheck(CDN) {
  try {
    const m = await import(`${CDN}/firebase-app-check.js`);
    return (app) => { try { m.initializeAppCheck(app, { provider: new m.ReCaptchaEnterpriseProvider(SITE_KEY), isTokenAutoRefreshEnabled: true }); } catch (e) { console.warn('app check', e.message); } };
  } catch (e) { console.warn('app check', e.message); return () => {}; }
}
