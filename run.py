from audio_recorder import record_audio
from audio_to_text_converter import convert_to_text
from llm_query import ask_llm
from text_to_audio import speak

print("🚀 Local Assistant Started")

while True:

    print("\n🎤 Speak now...")

    audio_file = record_audio()

    print("📝 Converting speech to text...")

    user_text = convert_to_text(audio_file)

    print(f"\nYou: {user_text}")

    if user_text.lower() in ["exit", "quit", "bye"]:
        break

    print("\n🤖 Thinking...")

    response = ask_llm(user_text)

    print(f"\nAI: {response}")

    print("\n🔊 Speaking...")

    speak(response)


print("👋 Goodbye")