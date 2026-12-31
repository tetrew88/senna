"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerMetadataEvents.scenarioTriggerDescriptionUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioTriggerDescriptionUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioTriggerDescriptionUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioTriggerDescriptionUpdated
    target = ScenarioTriggerTarget()
