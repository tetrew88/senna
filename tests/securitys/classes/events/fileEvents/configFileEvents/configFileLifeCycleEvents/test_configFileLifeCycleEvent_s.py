"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileLifeCycleEvents.configFileLifeCycleEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_configFileLifeCycleEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ConfigFileLifeCycleEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ConfigFileLifeCycleEvent
    target = ConfigFileTarget()
