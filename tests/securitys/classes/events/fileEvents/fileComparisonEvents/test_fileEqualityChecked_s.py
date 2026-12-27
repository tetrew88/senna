"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileComparisonEvents.fileEqualityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_fileEqualityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FileEqualityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FileEqualityChecked
    target = FileTarget()
