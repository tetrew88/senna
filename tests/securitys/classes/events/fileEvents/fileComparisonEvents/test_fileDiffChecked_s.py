"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileComparisonEvents.fileDiffChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_fileDiffChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FileDiffChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FileDiffChecked
    target = FileTarget()
