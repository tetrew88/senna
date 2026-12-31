"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerAccessErrors.scenarioTriggerAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioTriggerAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioTriggerAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioTriggerAccessError
    target = ScenarioTriggerTarget()
