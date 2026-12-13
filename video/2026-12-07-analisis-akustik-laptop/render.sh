set -e
cd /home/claude/vid
E="-c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p -r 30"
# intro 3.5s, outro 5s
ffmpeg -v error -y -framerate 30 -i g/intro.png -vf "format=yuv420p,loop=-1:1,trim=duration=3.5,fade=t=in:d=0.5,fade=t=out:st=3.0:d=0.5" $E s1.tmp.mp4 && mv s1.tmp.mp4 s1.mp4
ffmpeg -v error -y -framerate 30 -i g/outro.png -vf "format=yuv420p,loop=-1:1,trim=duration=5,fade=t=in:d=0.5,fade=t=out:st=4.4:d=0.6" $E s3.tmp.mp4 && mv s3.tmp.mp4 s3.mp4
T=( "c1 0.3 13.2" "c2 13.2 16.2" "c3 16.2 24.0" "c4 24.0 32.5" "c5 32.5 37.0" "c6 37.0 48.7" "c7 48.7 55.5" "c8 55.5 61.6" "c9 61.6 68.3" )
IN="-loop 1 -framerate 30 -i g/bg.png -ss 3.4 -t 68.4 -i raw.webm"
FC="[0:v]trim=duration=68.4,setpts=PTS-STARTPTS[bg];[1:v]fps=30,scale=1376:774:flags=lanczos,setpts=PTS-STARTPTS[sc];[bg][sc]overlay=272:52[v0]"
i=2; prev=v0
for t in "${T[@]}"; do set -- $t
  IN="$IN -loop 1 -framerate 30 -t 68.4 -i g/$1.png"
  d=$(python3 -c "print(round($3-$2-0.35,2))")
  FC="$FC;[$i:v]format=rgba,fade=t=in:st=$2:d=0.35:alpha=1,fade=t=out:st=$d:d=0.35:alpha=1[k$i]"
  FC=${FC/fade=t=out:st=$d/fade=t=out:st=$(python3 -c "print(round($3-0.35,2))")}
  FC="$FC;[$prev][k$i]overlay=0:0:enable='between(t,$2,$3)'[v$i]"; prev=v$i; i=$((i+1))
done
FC="$FC;[$prev]format=yuv420p[out]"
ffmpeg -v error -y $IN -filter_complex "$FC" -map "[out]" -t 68.4 $E -an s2.tmp.mp4 && mv s2.tmp.mp4 s2.mp4
printf "file s1.mp4\nfile s2.mp4\nfile s3.mp4\n" > list.txt
ffmpeg -v error -y -f concat -safe 0 -i list.txt -c copy out.tmp.mp4
ffmpeg -v error -y -i out.tmp.mp4 -f lavfi -i anullsrc=r=48000:cl=stereo -c:v copy -c:a aac -shortest PBC_Room_Acoustic_Analysis_EN.mp4
rm out.tmp.mp4
