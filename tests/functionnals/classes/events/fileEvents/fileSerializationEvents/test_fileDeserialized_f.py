"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileSerializationEvents.fileDeserialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_fileDeserialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FileDeserialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FileDeserialized
    target = FileTarget()
