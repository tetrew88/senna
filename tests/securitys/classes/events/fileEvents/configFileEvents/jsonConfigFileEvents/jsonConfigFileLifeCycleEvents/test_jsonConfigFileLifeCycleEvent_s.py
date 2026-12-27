"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileLifeCycleEvents.jsonConfigFileLifeCycleEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonConfigFileLifeCycleEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonConfigFileLifeCycleEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonConfigFileLifeCycleEvent
    target = JsonConfigFileTarget()
