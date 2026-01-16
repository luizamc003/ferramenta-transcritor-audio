import whisper
import os

# Carrega o modelo (pode usar "base", "small", "medium", "large")
model = whisper.load_model("medium")

# # # Loop para transcrever os arquivos de 2 a 6
# for i in range(2, 7):
#     audio_path = f"/home/luiza/Downloads/audio{i}.mp3"
    
#     print(f"🔊 Transcrevendo: {audio_path}")
#     result = model.transcribe(audio_path, language="pt")

#     # Criar o nome do arquivo de saída
#     nome_arquivo = os.path.splitext(os.path.basename(audio_path))[0] + "_transcricao.txt"
#     saida_path = os.path.join(os.path.dirname(audio_path), nome_arquivo)

#     # Salvar o texto transcrito
#     with open(saida_path, "w", encoding="utf-8") as f:
#         f.write(result["text"])

#     print(f"✅ Transcrição concluída e salva em:\n{saida_path}\n")


audio_path = "/home/luiza/Downloads/audio6.mp3"
# Transcreve o áudio
result = model.transcribe(audio_path, language="pt")


# Criar o nome do arquivo de saída
nome_arquivo = os.path.splitext(os.path.basename(audio_path))[0] + "_transcricao.txt"
saida_path = os.path.join(os.path.dirname(audio_path), nome_arquivo)

# Salvar em arquivo .txt
with open(saida_path, "w", encoding="utf-8") as f:
    f.write(result["text"])

print(f"✅ Transcrição concluída e salva em:\n{saida_path}")

print(result)
