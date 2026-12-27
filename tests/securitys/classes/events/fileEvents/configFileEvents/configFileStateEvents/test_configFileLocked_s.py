"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileStateEvents.configFileLocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_configFileLocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ConfigFileLocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ConfigFileLocked
    target = ConfigFileTarget()
