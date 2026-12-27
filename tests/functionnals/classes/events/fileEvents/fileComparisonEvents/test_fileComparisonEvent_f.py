"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileComparisonEvents.fileComparisonEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_fileComparisonEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FileComparisonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FileComparisonEvent
    target = FileTarget()
