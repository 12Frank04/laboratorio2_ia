import numpy as np
from image_processing.transform import convertir_grises, ajustar_brillo

def test_grises():
    img = np.zeros((10,10,3), dtype=np.uint8)
    res = convertir_grises(img)
    assert res.shape == (10,10)

def test_brillo():
    img = np.zeros((10,10), dtype=np.uint8)
    res = ajustar_brillo(img)
    assert res.shape == (10,10)