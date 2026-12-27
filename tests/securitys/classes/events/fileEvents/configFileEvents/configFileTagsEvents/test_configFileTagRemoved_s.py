"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileTagsEvents.configFileTagRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_configFileTagRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ConfigFileTagRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ConfigFileTagRemoved
    target = ConfigFileTarget()
