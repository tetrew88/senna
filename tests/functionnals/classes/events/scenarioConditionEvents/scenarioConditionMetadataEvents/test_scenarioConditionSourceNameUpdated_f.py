"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionMetadataEvents.scenarioConditionSourceNameUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioConditionSourceNameUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioConditionSourceNameUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioConditionSourceNameUpdated
    target = ScenarioConditionTarget()
