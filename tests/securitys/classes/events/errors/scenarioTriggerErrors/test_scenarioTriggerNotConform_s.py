"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioTriggerNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioTriggerNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioTriggerNotConform
    target = ScenarioTriggerTarget()
