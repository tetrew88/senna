"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileTagsEvents.jsonConfigFileTagRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonConfigFileTagRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonConfigFileTagRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonConfigFileTagRemoved
    target = JsonConfigFileTarget()
