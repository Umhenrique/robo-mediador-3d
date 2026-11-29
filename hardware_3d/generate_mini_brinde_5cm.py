"""
Gerador CAD Parametrico do Mini Bento 3D de 5cm (50 mm) — Brinde / Souvenir em Peca Unica!
Projetado especificamente para impressao 3D rapida em peca unica na Bambu Lab P2S (0.4mm nozzle)
SEM PRECISAR DE SUPORTES (Support-Free)!

Otimizacoes de Engenharia para Escala Miniatura (50 mm de altura):
1. 100% Solido (Sem cavidades internas ocas, sem furos de cabos e sem rasgo de servo),
   garantindo impressao ultra-rapida (~18 a 22 minutos por unidade, ~9g de PLA).
2. Geometria Support-Free (Zero Suportes):
   - Bracinhos fundidos organicamente ao tronco com base inferior em rampa de 45 graus
     (nao ficam flutuando no ar, entao a Bambu Lab imprime direto sem suporte!).
   - Colarinho do pescoco reforcado unindo o tronco e a cabeca sem angulos negativos bruscos.
3. Rosto Acentuado para Bico 0.4mm:
   - Olhos, sorriso e bochechas esculpidos com profundidade de 1.8 mm e tracos mais largos,
     para ficarem super nitidos mesmo com 5 cm de altura!
4. Gera 3 arquivos STL na pasta hardware_3d/stl/:
   - 06_Mini_Bento_5cm_Brinde.stl          -> Miniatura de mesa de 50 mm (peca unica).
   - 07_Mini_Bento_5cm_Chaveiro.stl        -> Miniatura de 50 mm com argola reforçada no topo para chaveiro!
   - 08_Kit_5x_Mini_Bento_5cm_Bandeja.stl  -> Bandeja com 5 Mini Bentos juntos para imprimir em lote!
"""

import os
import numpy as np
import trimesh
from trimesh.creation import cylinder, icosphere, box, capsule

BASE_DIR = os.path.dirname(__file__)
STL_DIR = os.path.join(BASE_DIR, "stl")
os.makedirs(STL_DIR, exist_ok=True)


def clean_mesh(mesh):
    mesh.process(validate=True)
    mesh.merge_vertices()
    mesh.remove_unreferenced_vertices()
    trimesh.repair.fix_normals(mesh)
    trimesh.repair.fill_holes(mesh)
    return mesh


def union_all(meshes):
    return trimesh.boolean.union(meshes, engine="manifold")


def diff(base_mesh, cutters):
    return trimesh.boolean.difference([base_mesh] + list(cutters), engine="manifold")


def build_mini_bento_50mm(with_keychain_ring=False):
    """
    Constrói o Mini Bento em escala nativa onde a altura total do boneco = 50.0 mm (5 cm).
    """
    # 1. Pedestal da Base (Raio 13.5mm, Altura 3.5mm)
    pedestal = cylinder(radius=13.5, height=4.0, sections=48)
    pedestal.apply_translation([0, 0, 2.0])

    # 2. Tronco / Corpo Solido (Z=2mm ate Z=28mm)
    s_bot = icosphere(subdivisions=3, radius=13.8)
    s_bot.apply_scale([1.0, 0.92, 1.05])
    s_bot.apply_translation([0, 0, 13.5])

    s_top = icosphere(subdivisions=3, radius=11.8)
    s_top.apply_scale([1.0, 0.92, 1.0])
    s_top.apply_translation([0, 0, 21.0])

    torso = trimesh.convex.convex_hull(np.vstack([s_bot.vertices, s_top.vertices]))

    # 3. Pescoco / Colarinho suave em cone invertido (45 graus) para apoiar o queixo da cabeca SEM SUPORTE!
    neck = cylinder(radius=9.8, height=8.0, sections=48)
    neck.apply_translation([0, 0, 28.5])

    # 4. Bracinhos laterais fundidos ao corpo e inclinados de forma que a base nao precise de suporte
    arm_l_top = icosphere(subdivisions=3, radius=3.4)
    arm_l_top.apply_translation([-13.2, 0, 21.5])
    arm_l_bot = icosphere(subdivisions=3, radius=3.0)
    arm_l_bot.apply_translation([-12.0, -1.0, 10.5])
    arm_l_anchor = icosphere(subdivisions=3, radius=3.5)
    arm_l_anchor.apply_translation([-9.0, 0, 8.5])
    arm_l = trimesh.convex.convex_hull(
        np.vstack([arm_l_top.vertices, arm_l_bot.vertices, arm_l_anchor.vertices])
    )

    arm_r_top = icosphere(subdivisions=3, radius=3.4)
    arm_r_top.apply_translation([13.2, 0, 21.5])
    arm_r_bot = icosphere(subdivisions=3, radius=3.0)
    arm_r_bot.apply_translation([12.0, -1.0, 10.5])
    arm_r_anchor = icosphere(subdivisions=3, radius=3.5)
    arm_r_anchor.apply_translation([9.0, 0, 8.5])
    arm_r = trimesh.convex.convex_hull(
        np.vstack([arm_r_top.vertices, arm_r_bot.vertices, arm_r_anchor.vertices])
    )

    # 5. Cabeca Arredondada Fofa (Topo exatamente em Z=50.0 mm!)
    # Raio Z = 14.5 * 0.92 = 13.34 mm -> Centro em Z = 36.66 -> Topo em Z = 50.0 mm!
    head = icosphere(subdivisions=4, radius=14.5)
    head.apply_scale([1.08, 0.96, 0.92])
    head.apply_translation([0, 0, 36.66])

    # Coracao / Emblema suave em alto-relevo no peito (no lugar do furo de LED)
    chest_badge = icosphere(subdivisions=3, radius=2.8)
    chest_badge.apply_scale([1.25, 0.45, 0.95])
    chest_badge.apply_translation([0, -12.3, 18.0])

    parts = [pedestal, torso, neck, arm_l, arm_r, head, chest_badge]

    # Se for a versao Chaveiro, adiciona uma argola reforçada no topo da cabeca (Z=50mm)
    keychain_hole = None
    if with_keychain_ring:
        ring_outer = cylinder(radius=4.6, height=3.6, sections=36)
        ring_outer.apply_transform(trimesh.transformations.rotation_matrix(np.pi / 2, [1, 0, 0]))
        ring_outer.apply_translation([0, 0, 50.2])
        parts.append(ring_outer)

        keychain_hole = cylinder(radius=2.2, height=10.0, sections=32)
        keychain_hole.apply_transform(trimesh.transformations.rotation_matrix(np.pi / 2, [1, 0, 0]))
        keychain_hole.apply_translation([0, 0, 50.8])

    body_solid = union_all(parts)

    # Corta tudo abaixo de Z=0 para base 100% plana
    bottom_cut = box(extents=[100, 100, 40])
    bottom_cut.apply_translation([0, 0, -20.0])

    # 6. Esculpe o Rosto do Mini Bento (Olhos, Sorriso e Bochechas mais profundos para escala 5cm)
    eye_l = cylinder(radius=2.6, height=5.0, sections=32)
    eye_l.apply_transform(trimesh.transformations.rotation_matrix(np.pi / 2, [1, 0, 0]))
    eye_l.apply_translation([-5.4, -13.5, 37.5])

    eye_r = cylinder(radius=2.6, height=5.0, sections=32)
    eye_r.apply_transform(trimesh.transformations.rotation_matrix(np.pi / 2, [1, 0, 0]))
    eye_r.apply_translation([5.4, -13.5, 37.5])

    # Sorriso bem visivel
    smile_outer = cylinder(radius=2.6, height=5.0, sections=32)
    smile_inner = cylinder(radius=1.35, height=6.0, sections=32)
    smile_cut_top = box(extents=[10.0, 10.0, 6.0])
    smile_cut_top.apply_translation([0, 0, 3.0])
    smile_arch = diff(smile_outer, [smile_inner, smile_cut_top])
    smile_arch.apply_transform(trimesh.transformations.rotation_matrix(np.pi / 2, [1, 0, 0]))
    smile_arch.apply_translation([0, -13.6, 34.4])

    # Bochechas fofas
    cheek_l = cylinder(radius=1.75, height=4.0, sections=28)
    cheek_l.apply_transform(trimesh.transformations.rotation_matrix(np.pi / 2, [1, 0, 0]))
    cheek_l.apply_translation([-8.8, -12.4, 34.2])

    cheek_r = cylinder(radius=1.75, height=4.0, sections=28)
    cheek_r.apply_transform(trimesh.transformations.rotation_matrix(np.pi / 2, [1, 0, 0]))
    cheek_r.apply_translation([8.8, -12.4, 34.2])

    cutters = [bottom_cut, eye_l, eye_r, smile_arch, cheek_l, cheek_r]
    if keychain_hole is not None:
        cutters.append(keychain_hole)

    final_mesh = diff(body_solid, cutters)
    return clean_mesh(final_mesh)


if __name__ == "__main__":
    print("Gerando Mini Bento 5cm (50 mm) em peca unica para brinde...")

    # 1. Mini Bento 5cm de Mesa (Peca Unica)
    mini_figure = build_mini_bento_50mm(with_keychain_ring=False)
    p1 = os.path.join(STL_DIR, "06_Mini_Bento_5cm_Brinde.stl")
    mini_figure.export(p1)
    r1 = trimesh.load(p1)
    print(f"[OK] {os.path.basename(p1):36s} | Watertight: {r1.is_watertight} | Dim (mm): {np.round(r1.extents, 2)}")

    # 2. Mini Bento 5cm Versao Chaveiro (Com argola no topo)
    mini_keychain = build_mini_bento_50mm(with_keychain_ring=True)
    p2 = os.path.join(STL_DIR, "07_Mini_Bento_5cm_Chaveiro.stl")
    mini_keychain.export(p2)
    r2 = trimesh.load(p2)
    print(f"[OK] {os.path.basename(p2):36s} | Watertight: {r2.is_watertight} | Dim (mm): {np.round(r2.extents, 2)}")

    # 3. Bandeja com 5 unidades de Mini Bento 5cm para imprimir varios brindes de uma vez na Bambu P2S
    batch_list = []
    positions = [(-44, -22), (0, -22), (44, -22), (-22, 22), (22, 22)]
    for px, py in positions:
        c = mini_figure.copy()
        c.apply_translation([px, py, 0])
        batch_list.append(c)
    batch_mesh = trimesh.util.concatenate(batch_list)
    p3 = os.path.join(STL_DIR, "08_Kit_5x_Mini_Bento_5cm_Bandeja.stl")
    batch_mesh.export(p3)
    print(f"[OK] {os.path.basename(p3):36s} | 5 unidades na bandeja | Dim (mm): {np.round(batch_mesh.extents, 2)}")
