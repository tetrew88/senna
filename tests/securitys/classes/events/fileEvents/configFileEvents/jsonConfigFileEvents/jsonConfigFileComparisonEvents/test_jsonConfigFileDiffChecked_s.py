"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileComparisonEvents.jsonConfigFileDiffChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonConfigFileDiffChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonConfigFileDiffChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonConfigFileDiffChecked
    target = JsonConfigFileTarget()
