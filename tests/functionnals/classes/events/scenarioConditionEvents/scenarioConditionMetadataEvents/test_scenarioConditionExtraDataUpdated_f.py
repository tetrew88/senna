"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionMetadataEvents.scenarioConditionExtraDataUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioConditionExtraDataUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioConditionExtraDataUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioConditionExtraDataUpdated
    target = ScenarioConditionTarget()
