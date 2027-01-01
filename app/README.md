# Android companion app

This folder is intentionally separate from `frontend/` and `backend/`.

The Android app will provide the authorized notification listener that sends permitted
notification previews to the backend. It will not bypass read receipts, access private
message history without platform authorization, or send messages without an explicit user
approval flow.

The Android Studio project will be initialized in the next mobile-specific feature branch
once the local Android SDK and emulator/device workflow are selected.
