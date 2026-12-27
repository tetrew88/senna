"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileTagsEvents.configFileTagAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_configFileTagAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ConfigFileTagAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ConfigFileTagAdded
    target = ConfigFileTarget()
