"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerStateErrors.scenarioTriggerStateError import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioTriggerStateError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioTriggerStateError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioTriggerStateError
    target = ScenarioTriggerTarget()
