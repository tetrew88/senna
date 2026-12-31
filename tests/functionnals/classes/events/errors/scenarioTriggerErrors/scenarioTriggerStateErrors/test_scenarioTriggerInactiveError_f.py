"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerStateErrors.scenarioTriggerInactiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioTriggerInactiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioTriggerInactiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioTriggerInactiveError
    target = ScenarioTriggerTarget()
