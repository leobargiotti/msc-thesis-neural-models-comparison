from PIL import Image, ImageDraw, ImageFont

def combine_images_with_legend(
    img1_path, img2_path, img3_path, img4_path,
    legend_path,
    cap1="Immagine 1", cap2="Immagine 2",
    cap3="Immagine 3", cap4="Immagine 4",
    output_path="output.png",
    target_size=(1645, 790),
    caption_font_size=22
):

    # --- Carica e standardizza immagini ---
    def load_and_resize(path):
        img = Image.open(path)
        return img.resize(target_size, Image.LANCZOS)

    img1 = load_and_resize(img1_path)
    img2 = load_and_resize(img2_path)
    img3 = load_and_resize(img3_path)
    img4 = load_and_resize(img4_path)

    legend = Image.open(legend_path)

    width, height = target_size

    # Font TTF affidabile e centrabile
    try:
        font = ImageFont.truetype("/Library/Fonts/Arial.ttf", caption_font_size)
    except:
        # Fallback 100% presente su tutte le installazioni Pillow
        font = ImageFont.truetype("DejaVuSans.ttf", caption_font_size)

    # Altezza area didascalia con padding
    caption_height = caption_font_size + 30

    # Dimensioni griglia immagini
    cell_height = height + caption_height
    grid_width = width * 2
    grid_height = cell_height * 2

    # La legenda viene messa in una colonna che matcha esattamente la griglia
    legend_col_width = legend.width
    legend_col_height = grid_height - 70

    # Creiamo colonna legenda bianca con altezza identica alla griglia
    legend_column = Image.new("RGB", (legend_col_width, legend_col_height), "white")

    # Centro legenda verticalmente *dentro la colonna*
    legend_y = (legend_col_height - legend.height) // 2
    legend_column.paste(legend, (0, legend_y))

    # Dimensioni finali
    final_width = grid_width + legend_col_width
    final_height = grid_height

    # Immagine finale
    final = Image.new("RGB", (final_width, final_height), "white")
    draw = ImageDraw.Draw(final)

    # Funzione per incollare immagine + didascalia centrata davvero
    def paste_with_caption(img, caption, x_offset, y_offset):
        final.paste(img, (x_offset, y_offset))

        # Calcolo bounding box del testo
        bbox = draw.textbbox((0, 0), caption, font=font)
        text_w = bbox[2] - bbox[0]
        text_h = bbox[3] - bbox[1]

        text_x = x_offset + (width - text_w) // 2 + 30
        text_y = y_offset + height + (caption_height - text_h) // 2

        draw.text((text_x, text_y), caption, fill="black", font=font)

    # Posiziona le immagini
    paste_with_caption(img1, cap1, 0, 0)
    paste_with_caption(img2, cap2, width, 0)
    paste_with_caption(img3, cap3, 0, cell_height)
    paste_with_caption(img4, cap4, width, cell_height)

    # Aggiungi la colonna legenda già centrata
    final.paste(legend_column, (grid_width, 0))

    final.save(output_path)
    print("Immagine salvata come:", output_path)


# ESEMPIO
combine_images_with_legend(
    "pain_1_plot_entropy.png",
    "pain_2_plot_entropy.png",
    "pleasure_1_plot_entropy.png",
    "pleasure_2_plot_entropy.png",
    "legenda.png",
    cap1="Pain Scenario - The Betrayed Secret",
    cap2="Pain Scenario - The Discovered Damage",
    cap3="Pleasure Scenario - The Gifted Ticket",
    cap4="Pleasure Scenario - The Found Object",
    output_path="output_entropy.png"
)