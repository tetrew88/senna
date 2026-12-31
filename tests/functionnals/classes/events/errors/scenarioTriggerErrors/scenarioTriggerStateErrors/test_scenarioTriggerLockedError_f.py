"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerStateErrors.scenarioTriggerLockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioTriggerLockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioTriggerLockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioTriggerLockedError
    target = ScenarioTriggerTarget()
