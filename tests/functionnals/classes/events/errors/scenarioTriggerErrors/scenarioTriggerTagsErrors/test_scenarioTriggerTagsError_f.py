"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerTagsErrors.scenarioTriggerTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioTriggerTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioTriggerTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioTriggerTagsError
    target = ScenarioTriggerTarget()
