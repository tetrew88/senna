"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioAccessEvents.scenarioAccessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioAccessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioAccessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioAccessEvent
    target = ScenarioTarget()
