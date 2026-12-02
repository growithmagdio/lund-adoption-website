CDN = "https://d8j0ntlcm91z4.cloudfront.net/user_3GRAXR48bBDDxLdKefeO7mdujTi/"
WP = "https://lundvt.org/wordpress/wp-content/uploads/"

# local file name -> remote source (downloaded into assets/ by download-assets script)
IMAGES = {
    "hero-lake.png": CDN + "hf_20261202_103309_ba2257d2-dfd6-4aec-bb06-0272c7c66e4d.png",
    "farmhouse.png": CDN + "hf_20261202_103310_7795b0d2-f046-4cda-9f87-59aab9c34fb1.png",
    "adoption-hands.png": CDN + "hf_20261202_103309_ed852a19-1525-4f8b-a470-92473f499011.png",
    "nursery.png": CDN + "hf_20261202_103309_dc30c588-6bf1-4d6f-b6f9-0fb119087cf8.png",
    "classroom.png": CDN + "hf_20261202_103310_555e9aae-c20a-4a5d-9d0d-21081b93c2a7.png",
    "residential.png": CDN + "hf_20261202_103309_b9e2f1cb-ca57-41cb-a826-e2c2ea2eaccb.png",
    "lake-event.png": CDN + "hf_20261202_103309_666f3182-bdab-4421-9a55-606b04794fa3.png",
    "joy-gifts.png": CDN + "hf_20261202_103309_b91e581f-3554-404d-b032-b913685584e9.png",
    "bicycle.png": CDN + "hf_20261202_104355_f5eba39d-fb64-4311-9ad1-8c0c0d431b52.png",
    "home-visit.png": CDN + "hf_20261202_104355_9f80b0a4-278a-4f0c-97cc-121ee644ec0d.png",
    "playground.png": CDN + "hf_20261202_104355_0fba097a-5058-4d2e-84ea-20f48c566e34.png",
    "memory-box.png": CDN + "hf_20261202_104355_ed648fe3-aee0-4fd7-a499-fcf2d4ebb030.png",
    "counseling-room.png": CDN + "hf_20261202_104355_bd90b28c-54c2-482c-83f1-bccb69bc0fbc.png",
    "office.png": CDN + "hf_20261202_104354_c5633371-9008-474d-81b5-4d8f1ef87032.png",
    "united-way.png": WP + "2024/11/uwnwvt_logo_white_letters.png",
}
VIDEOS = {
    "hero.mp4": CDN + "hf_20261202_103434_62c89bd7-5993-4455-8a0f-8d0e58c00fb3.mp4",
    "story.mp4": CDN + "hf_20261202_103456_796cb3d8-de1b-4a72-ac46-aaeb12f9d7b4.mp4",
}

LEADERS = [
    ("Liz Gamache", "President &amp; CEO", "2026/07/Liz-headshot.png"),
    ("Emily Hecker", "Director of Advancement", "2026/07/Emily-Hecker-Headshot_Square-1-150x150.jpg"),
    ("Timothy Keefe", "Chief Financial Officer", "2026/07/Tim-Keefe-Headshot_square-150x150.jpg"),
    ("Kim Laroche", "Director of Parent Child Center Services", "2026/07/Kim-Laroche-Headshot_square-150x150.jpg"),
    ("Howie LeBlanco", "Director of People &amp; Culture", "2026/07/Howie-LeBlanco-Headshot_square-scaled.jpg"),
    ("Yvonne Lockerby", "Chief Operations &amp; Compliance Officer", "2026/07/Yvonne-Lockerby-Headshot_square-scaled.jpg"),
    ("Karisa Thompson", "Director of Adoption", "2026/07/Karisa-Thompson-Headshot_square-1024x1024.jpg"),
    ("Sam Rhoads", "Director of Clinical Treatment Services", "2026/07/Sam-Rhoads-Headshot_square-scaled.jpg"),
]
BOARD = [
    ("John Hollar", "Chair", "2026/09/John-Hollar-headshot-v2-002.jpg"),
    ("Karen Vastine", "Vice Chair", "2020/10/karen-resize-2.jpg"),
    ("Lucy Abair", "Secretary", "2015/12/lucy-abair-150x150.jpg"),
    ("Meg O'Brien", "Treasurer", "2024/04/meg-obrien-headshot-1.jpg"),
    ("Darren Springer", "Immediate Past Chair", "2023/02/DS_square-e1725458377975.jpg"),
    ("Adam Bunting", "Trustee", "2025/04/adam-bunting-headshot-150x150.jpg"),
    ("Paige Church", "Trustee", "2023/06/PTC-square.jpg"),
    ("Hal Cohen", "Trustee", "2023/10/Hal-Photo-002-scaled-e1698168414771-1024x931.jpg"),
    ("Louise Gibbs", "Trustee", "2026/02/Louise-Gibbs-headshot.png"),
    ("Zachary Key", "Trustee", "2025/03/ZacK-Headshot.jpg"),
    ("Valerie Nikel", "Trustee", "2023/10/Valerie-Nikel-1024x1024.jpg"),
    ("Kimberlee Phelps", "Trustee", "2023/10/Kim-Phelps-1024x1024.jpg"),
    ("Hayden Pochop", "Trustee", "2024/11/Hayden-P-headshot-square-1.jpg"),
    ("Erin Regan", "Trustee", "2025/08/Erin-R-headshot.jpg"),
    ("Emily Smith", "Trustee", "2026/03/Emily-headshot_square-150x150.png"),
    ("Maribeth Spellman", "Trustee", "2024/04/Maribeth-Spellman-002-e1714144836909.jpg"),
    ("Laura Taylor", "Trustee", "2022/01/LTaylor-150x150.jpg"),
    ("Lisa Tiffin", "Trustee", "2026/06/Lisa-Tiffin-Headshot_square-1024x1024.jpg"),
    ("Anna Walls", "Trustee", "2023/02/Anna-Walls-Headshot-square.jpg"),
    ("Chris Yager", "Trustee", "2025/08/Yager-Square-Headshot.jpg"),
]


def team_file(name, path):
    ext = path.rsplit(".", 1)[1]
    slug = name.lower().replace("'", "").replace(" ", "-")
    return f"team/{slug}.{ext}"


for _n, _r, _p in LEADERS + BOARD:
    IMAGES[team_file(_n, _p)] = WP + _p
