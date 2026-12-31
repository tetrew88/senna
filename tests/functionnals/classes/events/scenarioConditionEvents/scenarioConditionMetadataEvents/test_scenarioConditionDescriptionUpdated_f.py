"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionMetadataEvents.scenarioConditionDescriptionUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioConditionDescriptionUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioConditionDescriptionUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioConditionDescriptionUpdated
    target = ScenarioConditionTarget()
