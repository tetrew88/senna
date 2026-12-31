"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerMetadataEvents.scenarioTriggerSourceNameUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioTriggerSourceNameUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioTriggerSourceNameUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioTriggerSourceNameUpdated
    target = ScenarioTriggerTarget()
