"""extra import"""
import unittest

"""core imports"""
from classes.homeAutomation.domiciles.places.place import *

class Test_domicilePlace_s(unittest.TestCase):
    """
        security testing class of the Place

            test list:
                a name can not write a false line in a log
                a very long name is refused
                a locked class does not change
                a falsified data does not create a place
                the path of a file does not go out of its folder
    """

    def setUp(self):
        self.place = Place(placeName="cuisine", placeType="kitchen", readOnly=False)

    def test_security_name_on_several_lines(self):
        for attribute, value in (("placeName", "cuisine"), ("placeType", "kitchen")):
            for name in ("place\nERROR false line", "place\r", "place\x1b[31m", "place\x00", "place\u2028false line"):
                with self.assertRaises(TypeError):
                    setattr(self.place, attribute, name)
            assert getattr(self.place, attribute) == value

    def test_security_very_long_name(self):
        with self.assertRaises(TypeError):
            self.place.placeName = "a" * 1000000
        assert self.place.placeName == "cuisine"

    def test_security_locked_class(self):
        self.place.lock()
        checksum = self.place.checksum

        for name, value in (("placeName", "salon"), ("placeType", "office"), ("placeLength", 3)):
            with self.assertRaises(PermissionError):
                setattr(self.place, name, value)
        assert self.place.update({"placeName": "salon"}) == False
        assert self.place.checksum == checksum

    def test_security_falsified_data(self):
        data = self.place.to_dict()

        for name, value in (("placeName", ["cuisine"]), ("placeType", {"a": 1}), ("placeLength", True), ("placePlanFile", "../../secret"), ("uuid", 1)):
            with self.assertRaises(TypeError):
                Place.__init_from_dict__({**data, name: value})

    def test_security_path_of_a_file(self):
        for path in ("/etc/passwd", "../secret.key", "plans/../../secret.key", "C:/Windows/a.svg", "\\\\server\\a.svg", "file://a.svg", "plans/a\x00.svg"):
            for name in ("placePlanFile", "placeModelFile"):
                with self.assertRaises(TypeError):
                    setattr(self.place, name, path)
                assert getattr(self.place, name) == ""
