# Instagram direct posting (Graph API): PARKED (30 Nov 2026)

Decision (owner): post by hand with the Meta Business Suite app for now (Reels = the `_IG` Short in Drive: Series/<NN Series>/<Ep>/Instagram/, with the cover and the caption.txt).

Where setup stopped (resume only if the owner asks)
- A Meta developer app and a business portfolio ("Third man publishing") exist under the owner's personal Facebook login; the app has the Instagram product with a never-expiring system-user token configuration (permissions instagram_basic, instagram_content_publish, ...) and https://thethirdman.vercel.app/ as the redirect URL.
- thethirdman.angle is added to the app (account id shown in the dashboard) but **cannot be linked**: Accounts Center says "Something went wrong" when adding it to the owner's Meta Account (it sits in a separate Meta Account), and the token dialog does not list it (only another account). Other accounts the owner tried work, so the problem is specific to thethirdman.angle.
- Likely fix: create a new Facebook profile from inside the thethirdman.angle Instagram app (Accounts Center -> Add accounts -> Create new Facebook account), use that login for developers.facebook.com, make a new portfolio and app, add thethirdman.angle as Instagram Tester (accept at instagram.com/accounts/manage_access/ -> Tester Invites), Generate token. Also check Settings -> Account status for restrictions.
- When a token exists: give it to the session through the secure credential form (never in chat or files; host graph.facebook.com or graph.instagram.com depending on the route); then write publish/instagram.py (container -> poll -> media_publish, tracker update, only when the owner asks). Needs the video on a public URL or the resumable upload route.
