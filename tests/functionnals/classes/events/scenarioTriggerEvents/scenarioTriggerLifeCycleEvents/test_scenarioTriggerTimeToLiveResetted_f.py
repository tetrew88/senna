"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerLifeCycleEvents.scenarioTriggerTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioTriggerTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioTriggerTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioTriggerTimeToLiveResetted
    target = ScenarioTriggerTarget()
