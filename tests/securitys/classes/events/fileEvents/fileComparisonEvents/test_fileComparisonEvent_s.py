"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileComparisonEvents.fileComparisonEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_fileComparisonEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FileComparisonEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FileComparisonEvent
    target = FileTarget()
