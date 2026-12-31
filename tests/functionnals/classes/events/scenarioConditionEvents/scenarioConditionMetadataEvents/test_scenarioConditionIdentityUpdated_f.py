"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionMetadataEvents.scenarioConditionIdentityUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioConditionIdentityUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioConditionIdentityUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioConditionIdentityUpdated
    target = ScenarioConditionTarget()
