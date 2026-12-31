# Kumi-DLP
### 汲み-dlp / OpenKumi (Yes, there are many names)
### A simple GUI wrapper for yt-dlp that handles cookies, requirements and stuff

yt-dlp is a powerful command-line tool for downloading videos and audio from YouTube and hundreds of other sites. It's pretty amazing, but it's kinda a pain to handle cookies, updates and all that technical stuff. So, I made a GUI window for it :3. Just enter the link and it scoops the file for you.

### IMPORTANT!!!
This project is a work in progress. Currently, only Youtube is supported. Also I am not perfect, so expect bugs. Unless I am perfect. Which, I am not.

### Features

- **Easy cookie handling**: Import cookies from your browser, so you don't get a headache trying to download age-restricted or members-only videos you can already watch. Yay!
- **Requirement management**: Automatically manages requirements like ffmpeg or Deno, so you don't have to hunt them down. Yay! Again!
- **Keeps yt-dlp updated (To be implemented)**: Automatically checks for updates when launched, since sites change and old yt-dlp versions stop working. You can choose between automatic and manual updates.

### Privacy
Kumi-DLP has zero cloud or account crap. There's no telemetry and no analytics, which is somehow a RARE thing in this day and age. I'm disappointed.

The only network traffic is:
- **Your downloads:** straight from the site you're downloading from
- **Updates:** checking for and fetching new yt-dlp versions
- **Library fetching** basically downloading the required libraries and fonts that KumiDLP needs to run, such as the youtube JS player API or the required pip libraries.

Your browser cookies are read locally and passed to yt-dlp on your own machine. They are never sent anywhere except to the site they belong to, the same as your browser would. (YouTube itself may still want you signed in, but that's between you and YouTube.)

### Installation
Download the .deb from releases, then `sudo apt install ~/Downloads/KumiDLP.deb`. Or y'know, C L I C K   T H E   F I L E. Afterwards you can find it in your menu.
Note that the first launch will be slow due to the installation of yt-dlp
### Please be nice
Only download content you have the right to download, and respect each site's terms.

### AI use disclaimer
> "Imagine a world where AI slopcode is so prevalent that actual humans need to say that they did the work themselves... Oh wait, it's **this** world" - Cogotl

This project is primarily coded by an ORGANIC human brain, using HUMAN traits like BODY HEAT and BURNOUT. AI assistance was kept to a minimum, and was primarily used for debugging hints and **minimal** CSS styling within the config menu. I did my best not to rely on AI.

### License
Kumi-DLP's code, assets and whatnot are available under the Apache 2.0 license (see LICENSE for details). All individual requirements and dependencies, like yt-dlp, are under their own licenses and remain the intellectual property of their creators.