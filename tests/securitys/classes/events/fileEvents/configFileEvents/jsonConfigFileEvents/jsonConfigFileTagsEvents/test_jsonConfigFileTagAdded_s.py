"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileTagsEvents.jsonConfigFileTagAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonConfigFileTagAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonConfigFileTagAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonConfigFileTagAdded
    target = JsonConfigFileTarget()
