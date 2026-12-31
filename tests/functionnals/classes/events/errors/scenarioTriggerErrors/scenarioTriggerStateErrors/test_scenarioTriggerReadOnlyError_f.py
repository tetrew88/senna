"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerStateErrors.scenarioTriggerReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioTriggerReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioTriggerReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioTriggerReadOnlyError
    target = ScenarioTriggerTarget()
