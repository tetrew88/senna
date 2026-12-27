"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileLifeCycleEvents.configFileInitialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_configFileInitialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ConfigFileInitialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ConfigFileInitialized
    target = ConfigFileTarget()
