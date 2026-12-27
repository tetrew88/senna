"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileStateEvents.configFileConformityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_configFileConformityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ConfigFileConformityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ConfigFileConformityChecked
    target = ConfigFileTarget()
