"""Write the two-material 3MF in installed coordinates, using FreeCAD Python."""
from pathlib import Path
import sys
from xml.etree import ElementTree as ET
from zipfile import ZipFile, ZIP_DEFLATED
import FreeCAD as App

CORE = 'http://schemas.microsoft.com/3dmanufacturing/core/2015/02'
REL = 'http://schemas.openxmlformats.org/package/2006/relationships'
TYPES = 'http://schemas.openxmlformats.org/package/2006/content-types'
PUBLIC = Path(__file__).resolve().parent.parent
KITS = ('ld2450', 'ld2460', 'closet-pir-2450-2410c', 'closet-pir-2460-2410c')


def xml(node):
    return ET.tostring(node, encoding='utf-8', xml_declaration=True)


def aligned_project(kit):
    directory = PUBLIC / 'models' / kit
    doc = App.openDocument(str(directory / (kit + '.FCStd')))
    model = ET.Element('model', xmlns=CORE, unit='millimeter')
    resources = ET.SubElement(model, 'resources')
    materials = ET.SubElement(resources, 'basematerials', id='1')
    ET.SubElement(materials, 'base', name='Opaque PLA', displaycolor='#ECEBE6FF')
    ET.SubElement(materials, 'base', name='Clear PETG', displaycolor='#BDE4EA80')
    component_ids = []
    for part_id, part in enumerate(doc.Printed.Group, start=2):
        material = '1' if part.Name == 'Light_pipe' else '0'
        obj = ET.SubElement(resources, 'object', id=str(part_id), type='model',
                            name=part.Name, pid='1', pindex=material)
        mesh = ET.SubElement(obj, 'mesh')
        vertices = ET.SubElement(mesh, 'vertices')
        triangles = ET.SubElement(mesh, 'triangles')
        import MeshPart
        solid = MeshPart.meshFromShape(Shape=part.Shape, LinearDeflection=.035,
                                       AngularDeflection=.10, Relative=False)
        if not solid.isSolid() or solid.countComponents() != 1:
            raise ValueError(part.Name)
        pts, faces = solid.Topology
        for v in pts:
            ET.SubElement(vertices, 'vertex', x=f'{v.x:.6f}', y=f'{v.y:.6f}', z=f'{v.z:.6f}')
        for a, b, c in faces:
            ET.SubElement(triangles, 'triangle', v1=str(a), v2=str(b), v3=str(c))
        component_ids.append(str(part_id))
    assembly_id = str(int(component_ids[-1]) + 1)
    assembly = ET.SubElement(resources, 'object', id=assembly_id, type='model',
                             name='Installed plastics - 14 mm drywall')
    components = ET.SubElement(assembly, 'components')
    for component in component_ids:
        ET.SubElement(components, 'component', objectid=component)
    ET.SubElement(ET.SubElement(model, 'build'), 'item', objectid=assembly_id)
    rels = ET.Element('Relationships', xmlns=REL)
    ET.SubElement(rels, 'Relationship', Target='/3D/3dmodel.model', Id='rel0',
                  Type='http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel')
    content = ET.Element('Types', xmlns=TYPES)
    ET.SubElement(content, 'Default', Extension='rels',
                  ContentType='application/vnd.openxmlformats-package.relationships+xml')
    ET.SubElement(content, 'Default', Extension='model',
                  ContentType='application/vnd.ms-package.3dmanufacturing-3dmodel+xml')
    with ZipFile(directory / (kit + '-aligned.3mf'), 'w', ZIP_DEFLATED) as package:
        for path, data in [('[Content_Types].xml', content), ('_rels/.rels', rels),
                           ('3D/3dmodel.model', model)]:
            package.writestr(path, xml(data))
    App.closeDocument(doc.Name)


if __name__ == '__main__':
    kit = sys.argv[1]
    if kit not in KITS:
        raise SystemExit('Select one print kit from ' + ', '.join(KITS))
    aligned_project(kit)
