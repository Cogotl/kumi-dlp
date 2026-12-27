# Kumi-DLP
### 汲み-dlp
### A simple GUI wrapper for yt-dlp that handles cookies, requirements and stuff

yt-dlp is a powerful command-line tool for downloading videos and audio from YouTube and hundreds of other sites. It's pretty amazing, but it's kinda a pain to handle cookies, updates and all that technical stuff. So, I made a GUI window for it :3. Just enter the link and it scoops the file for you.

### IMPORTANT!!!
This project is a work in progress and not ready for use yet.

### Features

- **Easy cookie handling**: Import cookies from your browser, so you don't get a headache trying to download age-restricted or members-only videos you can already watch. Yay!
- **Requirement management**: Automatically manages requirements like ffmpeg or Deno, so you don't have to hunt them down. Yay! Again!
- **Keeps yt-dlp updated**: Automatically checks for updates when launched, since sites change and old yt-dlp versions stop working. You can choose between automatic and manual updates.

### Privacy
Kumi-DLP has zero cloud or account crap. There's no telemetry and no analytics, which is somehow a RARE thing in this day and age. I'm disappointed.

The only network traffic is:
- **Your downloads:** straight from the site you're downloading from
- **Updates:** checking for and fetching new yt-dlp versions

Your browser cookies are read locally and passed to yt-dlp on your own machine. They are never sent anywhere except to the site they belong to, the same as your browser would. (YouTube itself may still want you signed in, but that's between you and YouTube.)

### Please be nice
Only download content you have the right to download, and respect each site's terms.

### AI use disclaimer
> "Imagine a world where AI slopcode is so prevalent that actual humans need to say that they did the work themselves... Oh wait, it's **this** world" - Cogotl

This project is coded entirely by an ORGANIC human brain, using HUMAN traits like BODY HEAT and BURNOUT. Ergo, every line of code has been typed by me, a SQUISHY HUMAN BEING.

### License
Kumi-DLP's code, assets and whatnot are available under the Apache 2.0 license (see LICENSE for details). All individual requirements and dependencies, like yt-dlp, are under their own licenses and remain the intellectual property of their creators.