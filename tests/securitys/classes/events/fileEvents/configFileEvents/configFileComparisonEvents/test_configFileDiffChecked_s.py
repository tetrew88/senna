"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileComparisonEvents.configFileDiffChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_configFileDiffChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ConfigFileDiffChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ConfigFileDiffChecked
    target = ConfigFileTarget()
