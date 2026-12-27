"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileStateEvents.jsonConfigFileConformityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonConfigFileConformityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonConfigFileConformityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonConfigFileConformityChecked
    target = JsonConfigFileTarget()
