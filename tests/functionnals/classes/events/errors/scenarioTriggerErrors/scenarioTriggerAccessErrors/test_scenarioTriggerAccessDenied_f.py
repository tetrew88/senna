"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerAccessErrors.scenarioTriggerAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioTriggerAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioTriggerAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioTriggerAccessDenied
    target = ScenarioTriggerTarget()
