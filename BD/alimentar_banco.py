# alimentar_banco.py
from database_manager import add_image

# --- COLOQUE AQUI AS INFORMAÇÕES DAS SUAS IMAGENS REAIS ---
# Exemplo de como adicionar uma imagem ao banco de dados

add_image(
    filename="foto_do_drone_01.jpg",
    file_path="images/foto_do_drone_01.jpg",
    capture_date="2025-07-15",
    latitude=-12.365,
    longitude=-55.688,
    source="UFLA - Universidade Federal de Lavras"
)

add_image(
    filename="sentinel_image_20230720.tif", 
    file_path="images/sentinel_image_20230720.tif",
    capture_date="2023-07-20",
    latitude=-3.4653,
    longitude=-62.2159,
    source="Sentinel-2"
)
# Adicione quantas imagens precisar...
print("\nProcesso de adição de imagens concluído.")