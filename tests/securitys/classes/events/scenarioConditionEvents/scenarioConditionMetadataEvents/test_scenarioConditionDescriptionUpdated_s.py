"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionMetadataEvents.scenarioConditionDescriptionUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioConditionDescriptionUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioConditionDescriptionUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioConditionDescriptionUpdated
    target = ScenarioConditionTarget()
