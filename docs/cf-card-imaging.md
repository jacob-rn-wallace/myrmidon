# Imaging the CompactFlash card

The PackBot's computer reportedly stores its operating system and software on a CompactFlash card (see the
prior art in the README, which describes a 512 MB card; the card in our unit is 256 MB). Take a full image of it
before the robot is powered. Done on our unit on 2026-12-23; see [cf-card-findings.md](cf-card-findings.md).

## Before removing the card
- All power disconnected. Take anti-static precautions.
- Photograph each board and connector before moving it.

## What can read it
The reader must show the card to the computer as a raw disk: a USB CompactFlash reader, a built-in CF slot, or a
CF-to-PC-Card adapter in an older laptop. A camera or printer that only offers files over USB will not do.

**Never format, initialise or repair the card.** If the computer offers to, choose Ignore or Cancel. Do not open
files on it. Image on whichever machine has the slot, then copy the image file.

## Linux
```
lsblk                                   # before and after inserting, to find the card (sdX)
sudo blockdev --setro /dev/sdX          # refuse writes
sudo dd if=/dev/sdX of=packbot-cf.img bs=1M status=progress
sudo sha256sum /dev/sdX packbot-cf.img  # the two must match
```

## macOS
```
diskutil list                           # before and after inserting, to find the card (diskN)
diskutil unmountDisk /dev/diskN         # if anything mounted
sudo dd if=/dev/rdiskN of=packbot-cf.img bs=1m
sudo shasum -a 256 /dev/rdiskN packbot-cf.img
```

Check the device name twice: `dd` with the wrong one can destroy a disk. If there are read errors, stop and do
not retry repeatedly.

## Afterwards
- Put the original card somewhere safe. Work from copies of the image.
- Keep two copies of the image on different disks.
- The image contains iRobot's software: never commit it here.
