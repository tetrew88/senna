"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileLifeCycleEvents.jsonFileLifeCycleEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonFileLifeCycleEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonFileLifeCycleEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonFileLifeCycleEvent
    target = JsonFileTarget()
