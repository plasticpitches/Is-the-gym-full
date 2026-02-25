This is a small python programme that checks if the saints sport gym is below 50% full and sends me an email so I get a notification on my phone, also writes occupancy data for csv so I can see when it tends to get busy. This is just something I did in about an hour for the sake of making my life easier- I want to go to the gym more but hate having to wait ages while people use the equipment that I need for my workouts.

If you're interested in using this: 
you may need to change the smtp server in line 72.
for password authorisation in icloud you need to set up an app specific password- this can be done on the icloud website.
this may not work with gmail as they no longer support "less secure" apps as of jan 2025 i.e. apps that log in just with password instead of their own bespoke "sign in with google" option.
You can change the checking threshold and interval as you see fit, I went for 50% as it seems low enough for my needs and 1-5 minutes so as not to get limited by the site.

For the csv output the days column 0-6 corresponds to monday-sunday
