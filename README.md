# exif-be-gone

*a tiny EXIF/GPS stripper for phone photos*

I take a lot of photos with my phone.
I like sharing them.
I do not like sharing where I was standing when I took them.

Phone JPEGs carry EXIF data. GPS coordinates. Phone model. The exact time.
Most of the time nobody needs that. Least of all strangers on the internet.

So I made this little thing.

## What it does

- Takes one photo, a few photos, or a whole folder
- Bakes in the rotation first, so portrait photos don't come out sideways
- Writes clean copies to a `stripped/` folder next to the originals
- Removes EXIF, GPS, XMP, comments, and the embedded thumbnail
- Prints the tag count before and after, so you can see it actually worked

Your originals are never touched. I don't trust a tool that edits the only copy, including my own.

## What it doesn't do

- It doesn't make a photo anonymous. If the photo itself shows where you were, stripping metadata won't hide that.
- JPEG copies are re-saved at quality 95. They look the same. They are not bit-for-bit identical to the original, so keep your originals if you care about that. I do.
- The colour profile is kept on purpose. It has no location data in it, and dropping it can shift the colours.

## Setup

You need Python 3 and Pillow.

```bash
python3 -m pip install Pillow
```

## Use

One photo:

```bash
python3 strip_exif.py bliss.jpg
```

A few:

```bash
python3 strip_exif.py one.jpg two.jpg three.jpg
```

A whole folder:

```bash
python3 strip_exif.py ~/Pictures/southern-bliss/
```

Clean copies land in `stripped/`, same filenames.

Works on JPEG, PNG, and WebP. Mac, Windows, Linux.

## Why I built it

I wanted to put some of my photos up on my own site and send a full-res copy to a friend for an edit challenge. I didn't want GPS data riding along to do it.

There are bigger tools that do this. This one is small enough that I can read every line of it myself. That was kind of the point.

## License

MIT. Take it, use it, fix it.
