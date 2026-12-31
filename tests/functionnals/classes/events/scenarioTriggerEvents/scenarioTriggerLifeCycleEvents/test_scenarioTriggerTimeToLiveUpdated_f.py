"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerLifeCycleEvents.scenarioTriggerTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioTriggerTimeToLiveUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioTriggerTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioTriggerTimeToLiveUpdated
    target = ScenarioTriggerTarget()
