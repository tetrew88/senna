"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerAttributeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioTriggerAttributeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioTriggerAttributeNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioTriggerAttributeNotConform
    target = ScenarioTriggerTarget()
