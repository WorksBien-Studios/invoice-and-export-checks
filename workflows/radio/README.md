# An RSS schedule example for OpenBroadcaster stations

[Original request](https://github.com/openbroadcaster/observer/issues/212)

Use [the grid](schedule.csv), [feed](feeds.xml) and [airplay history](history.csv). Aired GUID A is excluded. At 10:00 UTC, the 15-minute lock gives a 09:45 cutoff. Episode B was published at 09:00 and lasts 1,570 seconds. It fits the half hour, leaving 230 seconds. The 11:00 slot must hold for a fallback because B is already in the queue. Try shifting publication to 09:46. The first slot must hold and the second can select B.

For multiple shows create a ZIP containing one RSS 2.0 XML file per feed, named to match the feed column without the .xml extension. Use main for a single XML. Use exact GUIDs and a single station timeline with offsets. Include the header for an empty history. Confirm rights per slot. Use only public, unsigned enclosure links. A tie, missing duration or overrun holds the slot for review. In sequential mode the next unplayed episode takes precedence over a newer one that might fit.

The [optional hosted planner](https://review.worksbienstudios.com/radio/) exports a draft queue with hold reasons. Confirm all rights, fallback timing and actual play lengths locally. This tool does not fetch audio, write to OBServer or broadcast. The GraphQL sample checks a single slot with caller-supplied episode metadata.
