cd /home/claude/animated-zoo-media/studio/cartoon
while read t n; do f=out/za_ep18/fr/$(printf "%07.2f" $t)_$n.png; [ -f $f ] && continue; ffmpeg -nostdin -loglevel error -y -ss $t -i out/za_ep18/za_ep18.mp4 -frames:v 1 -vf scale=640:-2 $f; done < out/za_ep18/frame_times.txt
echo DONE
