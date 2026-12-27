"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileComparisonEvents.fileEqualityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_fileEqualityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FileEqualityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FileEqualityChecked
    target = FileTarget()
