# Launch media guide

## Captured assets

The images in `docs/assets/` were prepared for the v0.1.1 coordinated launch:

- `openinform-title.png`: original OpenInform title graphic, not a product
  screenshot. It labels the demonstration as synthetic.
- `controller-dashboard.png`: actual OpenInform controller interface after a
  successful DeviceSim lifecycle against an isolated controller.
- `controller-supported-models.png`: actual supported-models dialog from that
  controller.
- `controller-configuration.png`: actual generated switch configuration for
  the synthetic device, reviewed before publication.
- `netbox-controller.png` and `netbox-inventory.png`: actual disposable NetBox
  4.7.0 interface running the anonymously downloaded 0.1.1 plugin wheel, with
  a successful synchronization, one simulated device, and one link to a
  synthetic NetBox device.
- `openinform-overview.png`: composite of actual controller and NetBox
  screens for the organization profile.
- `openinform-demo.mp4`: silent, captioned 75-second presentation assembled
  from still captures of the actual demo screens, not a motion recording. The
  optional narration transcript is in [demo-script.md](demo-script.md).

All device data is synthetic. `192.0.2.199` is a documentation address.
`DeviceSim-Aggregation` is the simulator's USW-Aggregation. The linked NetBox
device, manufacturer, site, and controller are demonstration records. No
physical-device result, customer information, private host, or production
credential is included.

## Demo properties

The final video uses a 1440 by 900 frame, H.264 video, and a fast-start MP4
container. It has no audio. On-screen captions and the accompanying transcript
carry the explanation. The title card explicitly identifies the DeviceSim
source, and the NetBox section identifies manual synchronization.

The source controller commit is
`d899548e65fd99b4042f39b57d2767cd2b1b47c4`, tagged `v0.1.0`. The NetBox
screens use plugin commit `2afb83c1d18cfd958c01a15495b8bb0b7ef118f6`, tagged
`v0.1.1`, installed from the anonymously downloaded and checksum-verified
release wheel. NetBox is 4.7.0. The capture date is 2026-12-08.

## Accessibility and review

- Images have descriptive alternative text in the READMEs.
- Text in generated graphics uses explicit foreground and background colors.
- The captured application screens were reviewed at 1440 by 900 in their
  displayed light and dark themes. The title and caption graphics were also
  reviewed against their dark backgrounds. Do not artificially recolor the
  application interfaces.
- No claims depend solely on color. Device state and synchronization status
  are also printed as text.
- The video has no sound-only information and must be published with the
  transcript.
- Review the final images and every video segment for secrets and private
  information before publishing. Do not substitute screenshots from another
  environment without repeating that review.

## Updating the media

Re-record against the release being announced rather than leaving old UI
images beside a new feature list. Use a new disposable database, synthetic
records, documentation addresses, and demonstration-only credentials. Do not
capture decrypted DeviceSim traffic or generated device authkeys.

Keep the same distinction between simulated and hardware evidence. If a
physical-device recording is added later, identify its exact model, hardware
revision, firmware, controller version, and test conditions, and review its
network details before publication.

The local MP4 link works after these assets are committed to the parent
repository. For a faster social or organization-page experience, upload the
video to a GitHub release or discussion and replace the local link with the
resulting public media URL. Keep a local fallback and the transcript link.

## Rebuilding the generated media

From the parent repository root, run:

```sh
python3 docs/launch/render_demo.py
```

The script uses the screenshots in `docs/assets/` and writes the title,
organization overview, and MP4. Its intermediate frames go into the ignored
`openinform/tests/fixtures/fixcaps/launch-demo/rendered/` directory. The tested
tools were Pillow 12.3.0 and ffmpeg 8.1.2. The current font paths use the
Arial installation supplied with macOS; adjust `FONT` and `BOLD` when running
on another operating system. The script does not download anything or capture
new screens.
