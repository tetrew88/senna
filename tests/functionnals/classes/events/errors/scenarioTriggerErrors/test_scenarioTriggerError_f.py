"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerError import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioTriggerError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioTriggerError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioTriggerError
    target = ScenarioTriggerTarget()
