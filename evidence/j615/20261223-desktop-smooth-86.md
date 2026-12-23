# J615 (MacBook Air 15" M3): Desktop Frame Pacing on Saved Default `7.3.0-86` (23 December 2026)

- **Mac:** MacBook Air 15-inch, M3 (`J615`, `T8122`), firmware `27.2`, Fedora 45, Stage 2 `dev-8785b07e4bf4`.
- **Saved default boot:** `7.3.0-86.fc45.aurora.aarch64` (`461837dc`), `boot_id=a941150b-f949-4ae9-8e28-949da598e828`, SELinux `Enforcing`, `failed_units=0`, muted (`Volume: 0.03 [MUTED]`), no reboot, no sleep.
- **Desktop:** native GNOME Wayland (`gnome-shell-51.2-1.fc45.aurora2`, `mutter-51.2-6.fc45.aurora`, `mesa-aurora-dri-drivers-27.0.0-17.fc45.aurora` `ede6b1ff5d`), internal `eDP-1` `2880x1864` at `60.0 Hz`, GDK integer scale 2.
- **Tool:** `work/desktop-smooth/v2/run` (`control`, `pointer`, `gpu`), traces in `traces/perf/20261223-j615-desktop-smooth/`.

## Device Tree & Planes

- Live saved Stage 2 (`dev-8785b07e4bf4`): `DT dcp@28ec00000 absent [3]`, `DT dcp@31ac00000 [1, 1, 0, 1] absent`, `hardware cursor planes 0` (Stage 2 predates merged `linux#6801`; `7.4.0-aurora9` matched `t8122-j615.dtb` carries `apple,iomfb-surfaces=[1,1,0,0]`).

## Results

- **`control`:**
  - `overview0..3`: `55.73`, `56.24`, `60.0`, `60.01 Hz` (`1, 1, 0, 0` >1.5p)
  - `app_open`: `60.0 Hz` (`0` >1.5p)
  - `animation`: DCP `59.71 Hz` (`1` >1.5p, p50 `16.668 ms`), GTK `59.71 Hz` (`1` >1.5p)
- **`pointer`:**
  - `overview0..3`: `60.02`, `60.0`, `60.0`, `60.0 Hz` (`0/4` >1.5p)
  - `app_open`: `60.0 Hz` (`0` >1.5p)
  - `animation`: DCP `59.71 Hz` (`2` >1.5p), GTK `59.71 Hz` (`2` >1.5p)
  - `pointer`: DCP `59.86 Hz` (`1000` requests over `7.991 s`, `1` >1.5p, p50 `16.667 ms`, p99 `16.751 ms`)
- **`gpu`:**
  - `overview0..3`: `60.04`, `60.0`, `60.0`, `60.01 Hz` (`0/4` >1.5p)
  - `app_open`: `60.0 Hz` (`0` >1.5p)
  - `animation`: DCP `59.71 Hz` (`1` >1.5p), GTK `59.71 Hz` (`1` >1.5p)
  - `glmark2` `[build]` (`Apple M3 (G15G C0)`): `9228 FPS` (`0.108 ms`)

## Remaining for `working`

- Saved Stage 2 DTB refresh carrying `apple,iomfb-surfaces` (`linux#6801`) so HW cursor is live on the default boot, plus native KDE Wayland and window-drag measurement.
