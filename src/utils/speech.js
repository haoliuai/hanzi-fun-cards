let currentAudio = null

export function speak(audioText, char) {
  // Stop any current playback
  if (currentAudio) {
    currentAudio.pause()
    currentAudio = null
  }
  if ('speechSynthesis' in window) {
    window.speechSynthesis.cancel()
  }

  // Try pre-generated mp3 first
  if (char) {
    const audio = new Audio(`/audio/${char}.mp3`)
    currentAudio = audio
    audio.play().catch(() => {
      // Fallback to browser TTS if mp3 not found
      speakFallback(audioText)
    })
    return
  }

  speakFallback(audioText)
}

function speakFallback(text) {
  if (!('speechSynthesis' in window)) return
  window.speechSynthesis.cancel()

  // Filter out pinyin from audioText
  const parts = text.split(/[，,]/).map((s) => s.trim()).filter(Boolean)
  const hasPinyin = /[a-zA-Zāáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜ]/
  const zhParts = parts.filter((p) => !hasPinyin.test(p))
  const finalText = zhParts.length ? zhParts.join('，') : text

  const u = new SpeechSynthesisUtterance(finalText)
  u.lang = 'zh-CN'
  u.rate = 0.8
  u.pitch = 1.05
  window.speechSynthesis.speak(u)
}
