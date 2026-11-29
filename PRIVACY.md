# Super8 privacy policy

*Last updated: 29 November 2026*

Super8 is a video editor. This policy covers every version of it: the Microsoft Store, the Snap Store,
GitHub downloads and the source code.

## Super8 collects no data

You don't need an account to use Super8.

- Super8 has **no analytics**, **no tracking**, **no ads** and **no crash reporting**.
- Editing happens on your computer. **Your video, audio and image files are never uploaded** by Super8.
- Nothing you make is sent to the developer or to anyone else.

The only time Super8 uses the internet is when you use the optional **AI assistant** (below). Links in
its Help menu, such as **Donate with card**, open in your own web browser.

## What Super8 stores on your computer

- **Your projects:** `.s8proj` files saved where you choose. They list your media files by location;
  the media itself stays where it is.
- **Settings:** window and editing preferences (for example the last folder you used, monitor guides,
  the AI model you picked) and any graphics templates you save, in your user settings.
- **Your Claude sign-in**, if you sign in for the AI assistant: a sign-in token in Super8's own folder
  (`%APPDATA%\Super8\anthropic` on Windows, `~/.config/super8/anthropic` on Linux). **Sign out** in the
  AI Assistant tab deletes it.

You can delete any of these at any time. Your project and media files are never deleted automatically.

## The AI assistant (optional)

The AI assistant lets you ask Claude, by Anthropic, to look at your project and make edits. It is off
until you sign in, and it uses **your own Claude account**:

- **Signing in** happens on Anthropic's sign-in page in your browser, through Anthropic's official
  command-line tool (included with Super8). Super8 never sees your password or an API key.
- **What is sent, and only when you send the assistant a request:** your message and the conversation
  so far; the structure of your project (track and clip names, times, clip settings and the text of
  your titles); and still frames of your video at the moments Claude chooses to look at. Your media
  files themselves are not uploaded.
- This goes directly from your computer to Anthropic's API, under your Claude account. Anthropic's
  terms and privacy policy apply to it: <https://www.anthropic.com/legal/privacy>.
- The conversation is kept only in Super8's memory while the project is open; **New chat** clears it.
- Usage is billed by Anthropic to your Claude account, not by Super8.

## Donations

Donating is optional. **Donate with card** opens a Stripe page in your browser: your card details go
only to Stripe (<https://stripe.com/privacy>), and Super8 never sees them. The crypto addresses in the
app are just shown for you to copy.

## Changes to this policy

If this policy changes, the new version will be published at
<https://github.com/lmtrarbach/super8/blob/main/PRIVACY.md>, and its history is public in the repository.

## Contact

Questions about privacy or your data: open an issue at <https://github.com/lmtrarbach/super8/issues>.
