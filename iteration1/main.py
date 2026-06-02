from whisper_module import transcribe_audio
from pandas_module import create_dataframe
from analyze_module import analyze_speech

data = transcribe_audio("test1.wav")

df = create_dataframe(data)

report = analyze_speech(df)

for key, value in report.items():
    print(f"{key}: {value}")
