from langchain_ollama import OllamaEmbeddings

embed = OllamaEmbeddings(model="bge-m3:latest")

print(embed.embed_query("唔中意你"))
print(embed.embed_documents(['我喜欢你'], ['我讨厌你'], ['我还是细化你']))