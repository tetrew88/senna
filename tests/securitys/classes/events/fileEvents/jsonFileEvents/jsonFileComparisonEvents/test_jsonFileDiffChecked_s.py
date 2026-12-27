"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileComparisonEvents.jsonFileDiffChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonFileDiffChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonFileDiffChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonFileDiffChecked
    target = JsonFileTarget()
