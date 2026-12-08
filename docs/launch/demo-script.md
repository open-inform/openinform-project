# OpenInform 75-second demo script

## What this demonstrates

The controller captures use the public `v0.1.0` controller and its DeviceSim
tool. The NetBox captures use the anonymously downloaded `v0.1.1` plugin wheel
in disposable NetBox 4.7. DeviceSim supplies a synthetic USW-Aggregation with
documentation-only network addresses. No physical device or customer network
is shown.

The controller screens demonstrate a simulated adoption and provisioning
lifecycle. They do not demonstrate hardware acceptance of a configuration.
The NetBox screen demonstrates a successful read-only inventory snapshot and
manual synchronization, not automatic writes by the plugin.

## Recording setup

- Use a fresh browser profile at 1440 by 900 pixels, with browser zoom at 100
  percent. Record only the application viewport, not bookmarks, notifications,
  other tabs, or the desktop.
- Start a new disposable controller database. Use a known demonstration-only
  admin key, never a credential used anywhere else.
- Bind the controller to loopback for browser evaluation. Disable discovery.
  Do not expose the demo listener to a device or production network.
- Run DeviceSim against that isolated controller. Omit its optional decrypted
  capture directory so no device keys are written for the recording.
- Install the release wheel in a disposable NetBox stack. Create a synthetic
  NetBox device whose `openinform_id` custom field matches the simulated
  device if the shot will demonstrate linking.
- Set NetBox's controller URL to the isolated demo controller and synchronize.
  Confirm that no token, private host name, private address, customer name,
  or secret appears in the rendered page, URL, logs, or browser autofill.
- Check the screenshots in both light and dark mode. Keep the supplied images
  in their original light theme and use explicit colors in added graphics.

## Shot list and narration

| Time | Picture | Narration |
| --- | --- | --- |
| 0:00-0:08 | Title card, then the controller dashboard with the simulated device | OpenInform is an independent, self-hosted switch and wireless controller. Version 0.1.1 is now available for technical evaluation. |
| 0:08-0:22 | Controller device table; show the adopted synthetic USW-Aggregation | The controller handles discovery, adoption, configuration provisioning, monitoring, and firmware upgrades. This demonstration uses DeviceSim, not a physical switch. |
| 0:22-0:34 | Supported-devices dialog | Configuration is generated only for models with captured profiles. Unsupported models are not given a guessed configuration, and simulator results do not replace hardware testing. |
| 0:34-0:45 | Device configuration dialog with no secrets visible | The interface can show the configuration that a re-provision would generate. For the first hardware evaluation, use a spare device on an isolated network with a recovery path. |
| 0:45-1:01 | NetBox controller detail and successful inventory snapshot | OpenInform NetBox Plugin retrieves controller health and device inventory on demand. It keeps read-only snapshots and can link them to existing NetBox devices. |
| 1:01-1:10 | Highlight Synchronize now and the linked inventory row | Synchronization here is manual. The plugin does not provision devices or create and update ordinary NetBox inventory. |
| 1:10-1:15 | Release page and closing title | Try the isolated quick start, and send an installation or exact model-and-firmware report. The release and contribution links are below. |

The narration is approximately 180 words. Speak at a measured pace and allow
the important screens to remain legible. If a shot takes longer, lengthen the
video rather than rushing the explanation.

## On-screen captions

Use these exact captions, or a faithful shorter version that does not broaden
the claim:

1. `OpenInform 0.1.1 | Independent, self-hosted network control`
2. `Synthetic DeviceSim data - no physical device shown`
3. `Captured model profiles only; test exact hardware and firmware`
4. `Read-only inventory snapshots and manual synchronization`
5. `Evaluate in isolation. Report exact versions and results.`

Do not use the captions "production ready", "drop-in replacement", "all UniFi
devices", or "NetBox two-way sync".

## Capture and publication checklist

- [ ] The controller and DeviceSim runs completed without errors.
- [ ] The NetBox synchronization succeeded against the demo controller.
- [ ] The visible model, state, and device count match what the narration says.
- [ ] The recording includes the synthetic-data and manual-sync captions.
- [ ] Every frame has been reviewed for credentials and private information.
- [ ] The video has captions and a text transcript; it does not rely on audio
      alone.
- [ ] The final file has been watched once at normal speed.
- [ ] The public video URL has replaced the local link in both READMEs.
- [ ] The release tag and recording date accompany the published demo.

A silent video is acceptable when these captions and the transcript accompany
it. Do not describe a storyboard or still screenshot as a recorded demo.
