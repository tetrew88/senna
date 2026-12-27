"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileStateEvents.configFilePriorityChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_configFilePriorityChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ConfigFilePriorityChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ConfigFilePriorityChanged
    target = ConfigFileTarget()
