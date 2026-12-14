#!/usr/bin/env bash
# 批量生成教学视频：2 并发、单片失败自动重试 1 次、日志追加到 out/video/batch_log.txt
# 用法: bash tools/batch_videos.sh
export PATH="/c/Users/Lenovo/AppData/Local/Microsoft/WinGet/Packages/Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe/ffmpeg-9.1-full_build/bin:$PATH"
cd "$(dirname "$0")/.."
LOG=out/video/batch_log.txt
mkdir -p out/video

QUEUE=(
  "1C zh" "1C en" "2A zh" "2A en" "2B zh" "2B en" "2C zh" "2C en"
  "3A zh" "3A en" "3B zh" "3B en" "4A zh" "4A en" "4B zh" "4B en"
  "5A zh" "5A en" "5B zh" "5B en" "6A zh" "6A en" "7A zh" "7A en"
  "7B zh" "7B en"
)

run_one() {
  local key=$1 lang=$2 attempt
  for attempt in 1 2; do
    echo "=== [$(date +%H:%M:%S)] $key $lang (try $attempt) ===" >> "$LOG"
    if python tools/make_lesson_video.py "$key" "$lang" >> "$LOG" 2>&1; then
      echo "OK $key $lang" >> "$LOG"
      return 0
    fi
    sleep 5
  done
  echo "FAIL $key $lang" >> "$LOG"
  return 1
}

echo "######## 批量开始 $(date '+%F %H:%M:%S') 共 ${#QUEUE[@]} 片 ########" >> "$LOG"
for item in "${QUEUE[@]}"; do
  # 限流：最多 2 个并发（xargs 在 Windows git-bash 下 exec 环境超限，改用作业池）
  while [ "$(jobs -rp | wc -l)" -ge 2 ]; do sleep 3; done
  run_one $item &
done
wait
echo "######## 批量结束 $(date '+%F %H:%M:%S') ########" >> "$LOG"
tail -20 "$LOG"
