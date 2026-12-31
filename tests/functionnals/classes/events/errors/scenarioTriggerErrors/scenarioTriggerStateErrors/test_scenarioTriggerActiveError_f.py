"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerStateErrors.scenarioTriggerActiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioTriggerActiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioTriggerActiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioTriggerActiveError
    target = ScenarioTriggerTarget()
