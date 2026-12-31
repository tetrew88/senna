"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerMetadataEvents.scenarioTriggerExtraDataUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioTriggerExtraDataUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioTriggerExtraDataUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioTriggerExtraDataUpdated
    target = ScenarioTriggerTarget()
