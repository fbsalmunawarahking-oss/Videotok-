"""Bina botol ringkas dalam Blender dan eksport ke public/botol.glb."""
from pathlib import Path

import bpy

bpy.ops.wm.read_factory_settings(use_empty=True)


def bahan(nama, warna, kilat):
    m = bpy.data.materials.new(nama)
    m.use_nodes = True
    bsdf = m.node_tree.nodes["Principled BSDF"]
    bsdf.inputs["Base Color"].default_value = (*warna, 1)
    bsdf.inputs["Roughness"].default_value = kilat
    return m


def silinder(nama, jejari, tinggi, z, mat):
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=64, radius=jejari, depth=tinggi, location=(0, 0, z)
    )
    obj = bpy.context.object
    obj.name = nama
    obj.data.materials.append(mat)
    bevel = obj.modifiers.new("bevel", "BEVEL")
    bevel.width = 0.08
    bevel.segments = 4


badan = bahan("badan", (0.02, 0.35, 0.3), 0.25)
label = bahan("label", (0.9, 0.85, 0.7), 0.6)
tudung = bahan("tudung", (0.05, 0.05, 0.05), 0.35)

silinder("badan", 0.8, 2.4, 0.0, badan)
silinder("label", 0.82, 1.0, -0.1, label)
silinder("leher", 0.35, 0.5, 1.4, badan)
silinder("tudung", 0.42, 0.35, 1.75, tudung)

keluar = Path(__file__).resolve().parent.parent / "public" / "botol.glb"
bpy.ops.export_scene.gltf(filepath=str(keluar), export_format="GLB", export_apply=True)
print("Siap:", keluar)
