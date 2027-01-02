"""extra import"""
import os
import re
import shutil
import tempfile
import threading
import unittest
from unittest import mock

from PySide6.QtGui import QColor

"""core imports"""
from classes.tools.qtTools.pictureTool import *
from classes.tools.qtTools import pictureTool as toolModule
from tests.commons.commonClassTests_u import *

class Test_pictureTool_u(CommonClassTests_u, unittest.TestCase):
    """
        testing class of the PictureTool

            heritage:
                CommonClassTests_u

            test list (in addition to the inherited tests):
                creation
                names
                find_pictures
                read_picture
                turned photo
                create_screen_picture
                computer without Qt
    """

    coreClass = PictureTool

    @classmethod
    def setUpClass(cls):
        QtTool.create_application()

    def setUp(self):
        self.instance = PictureTool(id=1, readOnly=False)
        self.directory = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.directory, ignore_errors=True)

    def create_file(self, name: str, width: int = 40, height: int = 20):
        """
            method used for write a picture: red on its left half, blue on its right half
        """
        image = QImage(width, height, QImage.Format.Format_RGB32)

        for x in range(width):
            for y in range(height):
                image.setPixelColor(x, y, QColor("#ff0000" if x < width / 2 else "#0000ff"))

        path = os.path.join(self.directory, name)
        assert image.save(path) == True

        return path

    def test_creation(self):
        assert (self.instance.toolType, self.instance.toolName, self.instance.isConform) == ("pictureTool", "PictureTool", True)

        with self.assertRaises(TypeError):
            PictureTool(toolName=1)

    def test_names(self):
        assert all(PictureTool.check_picture_name_conformity(name) for name in ("a.jpg", "Été à la mer.PNG"))
        assert any(PictureTool.check_picture_name_conformity(name) for name in ("a.txt", ".a.jpg", "b/a.jpg", "b\\a.jpg", "a\n.jpg", 1, "")) == False
        assert PictureTool.get_picture_path(self.directory, "a.jpg") == os.path.join(self.directory, "a.jpg")
        assert PictureTool.get_picture_path(self.directory, "../a.jpg") == PictureTool.get_picture_path(1, "a.jpg") == ""

    def test_find_pictures(self):
        for name in ("b.png", "A.png", "c.bmp"):
            self.create_file(name)
        os.mkdir(os.path.join(self.directory, "folder.png"))
        open(os.path.join(self.directory, "text.txt"), "w").close()

        assert PictureTool.find_pictures(self.directory) == ["A.png", "b.png", "c.bmp"]
        assert PictureTool.find_pictures(self.directory, 2) == ["A.png", "b.png"]
        assert PictureTool.find_pictures(os.path.join(self.directory, "unknown")) == PictureTool.find_pictures(1) == PictureTool.find_pictures(self.directory, "1") == []

    def test_read_picture(self):
        path = self.create_file("a.png")

        # smaller, larger, and another proportion: the area is always filled, the center is kept
        for width, height in ((20, 10), (80, 40), (20, 20), (10, 20)):
            image = PictureTool.read_picture(path, width, height)
            assert (image.width(), image.height()) == (width, height)
            assert image.pixelColor(0, 5).red() > 200 and image.pixelColor(width - 1, 5).blue() > 200

        open(os.path.join(self.directory, "bad.png"), "w").close()
        for values in ((os.path.join(self.directory, "bad.png"), 5, 5), (path, 0, 5), (path, 5, 9000), (path, "5", 5), (1, 5, 5)):
            assert PictureTool.read_picture(*values) is None

    def test_turned_photo(self):
        path = self.create_file("a.jpg")

        with open(path, "rb") as photo:
            content = photo.read()
        # information of a phone held upright (exif, orientation 6)
        exif = b"Exif\x00\x00MM\x00*\x00\x00\x00\x08\x00\x01\x01\x12\x00\x03\x00\x00\x00\x01\x00\x06\x00\x00\x00\x00\x00\x00"
        with open(path, "wb") as photo:
            photo.write(content[:2] + b"\xff\xe1" + (len(exif) + 2).to_bytes(2, "big") + exif + content[2:])

        image = PictureTool.read_picture(path, 10, 20)
        assert image.pixelColor(5, 1).red() > 200 and image.pixelColor(5, 18).blue() > 200

    def test_create_screen_picture(self):
        image = PictureTool.read_picture(self.create_file("a.png"), 40, 20)
        picture = PictureTool.create_screen_picture(image, 2)
        assert (picture.width(), picture.devicePixelRatio()) == (40, 2)
        assert PictureTool.create_screen_picture(1) is PictureTool.create_screen_picture(image, 0) is PictureTool.create_screen_picture(QImage()) is None
        color = PictureTool.get_average_color(image)
        assert re.fullmatch("#[0-9a-f]{6}", color) is not None and color not in ("#ff0000", "#0000ff")
        assert PictureTool.get_average_color(1) == ""

        # Qt refuses a screen picture in another thread
        pictures = []
        thread = threading.Thread(target=lambda: pictures.append(PictureTool.create_screen_picture(image)))
        thread.start()
        thread.join()
        assert pictures == [None]

    def test_computer_without_qt(self):
        path = self.create_file("a.png")
        image = PictureTool.read_picture(path, 5, 5)

        with mock.patch.object(toolModule, "PICTURE_READER_IS_INSTALLED", False):
            assert PictureTool.read_picture(path, 5, 5) is PictureTool.create_screen_picture(image) is None
            assert PictureTool.get_average_color(image) == ""
