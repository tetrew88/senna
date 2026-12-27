"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileOperationEvents.configFileManipulationEvents.configFileMoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_configFileMoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ConfigFileMoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ConfigFileMoved
    target = ConfigFileTarget()
