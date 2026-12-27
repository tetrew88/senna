"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileStorageEvents.configFileSaved import *
from tests.commons.commonTargetEventTests_s import *

class Test_configFileSaved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ConfigFileSaved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ConfigFileSaved
    target = ConfigFileTarget()
