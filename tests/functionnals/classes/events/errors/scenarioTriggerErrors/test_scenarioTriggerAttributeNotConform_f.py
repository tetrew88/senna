"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioTriggerAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioTriggerAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioTriggerAttributeNotConform
    target = ScenarioTriggerTarget()
