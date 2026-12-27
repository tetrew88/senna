"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileLifeCycleEvents.configFileLifeCycleEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_configFileLifeCycleEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ConfigFileLifeCycleEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ConfigFileLifeCycleEvent
    target = ConfigFileTarget()
