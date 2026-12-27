"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileOperationEvents.configFileManipulationEvents.configFileCopied import *
from tests.commons.commonTargetEventTests_s import *

class Test_configFileCopied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ConfigFileCopied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ConfigFileCopied
    target = ConfigFileTarget()
