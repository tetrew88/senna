"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileSerializationEvents.fileDeserialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_fileDeserialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FileDeserialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FileDeserialized
    target = FileTarget()
