"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerLifeCycleEvents.scenarioTriggerTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioTriggerTimeToLiveResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioTriggerTimeToLiveResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioTriggerTimeToLiveResetted
    target = ScenarioTriggerTarget()
