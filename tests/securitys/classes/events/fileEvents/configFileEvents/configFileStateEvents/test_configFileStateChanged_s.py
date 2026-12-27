"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileStateEvents.configFileStateChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_configFileStateChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ConfigFileStateChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ConfigFileStateChanged
    target = ConfigFileTarget()
