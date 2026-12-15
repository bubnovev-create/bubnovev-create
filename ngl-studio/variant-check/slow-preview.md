# What happens when the first 3D finish arrives last?

Ask for a screen recording of two finishes loading in reverse order. A final screenshot can hide the moment when a shopper saw sand, read ink and clicked Add to cart.

Use a preview store with a disposable cart. The example below uses the fictional 600 mm lamps in the [sample catalogue](catalog.csv). Substitute two in-stock variants with visibly different finishes. No checkout is needed.

## Give the supplier this test

1. Start with an empty cart and cold cache. In a test build, hold the sand material response (use a test loader that can delay applying the finish if both options share a model) until the reviewer says to release it. Leave the ink material alone. Slowing the whole connection won't guarantee the order.
2. Choose sand (L60-S), then ink (L60-I) before sand finishes loading. Set quantity to two. While ink loads, look for a labelled loading state or the ink still. Record any moment when the page presents sand as the selected finish.
3. Wait for ink to render. Release sand. Rotate the lamp once. Check the finish again, including the thumbnail and selected controls. The late response must leave ink selected and visible.
4. Add once. Reload the cart. Expect one line for L60-I with quantity two. Record the variant identifier from the preview store alongside the customer-facing label.
5. Empty the cart. Repeat with the ink material unavailable. The agreed fallback should show the corresponding ink still and accessible option text. If the store allows ordering from that view, repeat the cart check. If it requires a preview, verify a clear explanation and a working recovery action.

## Record the decision

| Run | Evidence to attach | Acceptance decision |
| --- | --- | --- |
| Late sand response | Time of ink render, sand release and first rotation | Reject if the older finish replaces ink, even briefly |
| Reloaded cart | SKU, quantity and number of lines | Reject a different SKU, wrong quantity or duplicate |
| Missing ink material | Still, option text, retry or cart result | Reject an ambiguous finish or a dead end |

Copy into the handover ticket: build ___ / device ___ / browser ___ / expected fallback ___ / recording timestamps ___ / owner ___ / retest date ___.

The [CSV checker](README.md) compares captured states. Keep the recording too. A mismatch that corrects itself between captures can pass a spreadsheet check.

For a [WebGL implementation review with NGL Studio](https://nglabstudio.com/webgl-development/?utm_source=github&utm_medium=referral&utm_campaign=studio_late_preview_20261215), bring two public product options and the fallback you want shoppers to see.
