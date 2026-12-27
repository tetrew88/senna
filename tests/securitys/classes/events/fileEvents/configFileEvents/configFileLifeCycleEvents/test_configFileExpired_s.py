"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileLifeCycleEvents.configFileExpired import *
from tests.commons.commonTargetEventTests_s import *

class Test_configFileExpired_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ConfigFileExpired

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ConfigFileExpired
    target = ConfigFileTarget()
