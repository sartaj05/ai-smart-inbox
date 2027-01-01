# Android companion app

This folder is intentionally separate from `frontend/` and `backend/`.

## Recommended technology

Use a native Android application written in Kotlin with Jetpack Compose. This is the best
fit for the product because Android's `NotificationListenerService`, notification access
permission, background lifecycle, and device security controls are native platform APIs.

Planned supporting libraries:

- Retrofit and OkHttp for the FastAPI connection
- Kotlin coroutines for asynchronous work
- DataStore for local settings and permission state
- WorkManager for retryable background synchronization
- Room later, when local message caching is introduced

React Native and Flutter are not the first choice here because the notification listener
and background synchronization are more reliable with a native Android implementation.

The Android app will provide the authorized notification listener that sends permitted
notification previews to the backend. It will not bypass read receipts, access private
message history without platform authorization, or send messages without an explicit user
approval flow.

The Android Studio project will be initialized in the next mobile-specific feature branch.
