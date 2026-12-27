"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileSerializationEvents.fileSerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_fileSerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FileSerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FileSerialized
    target = FileTarget()
