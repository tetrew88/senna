"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioTriggerNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioTriggerNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioTriggerNotConform
    target = ScenarioTriggerTarget()
