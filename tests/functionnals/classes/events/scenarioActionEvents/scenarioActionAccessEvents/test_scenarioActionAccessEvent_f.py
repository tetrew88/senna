"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionAccessEvents.scenarioActionAccessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioActionAccessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioActionAccessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioActionAccessEvent
    target = ScenarioActionTarget()
