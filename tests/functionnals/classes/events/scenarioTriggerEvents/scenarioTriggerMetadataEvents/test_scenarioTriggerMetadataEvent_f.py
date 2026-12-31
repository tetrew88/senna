"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerMetadataEvents.scenarioTriggerMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioTriggerMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioTriggerMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioTriggerMetadataEvent
    target = ScenarioTriggerTarget()
