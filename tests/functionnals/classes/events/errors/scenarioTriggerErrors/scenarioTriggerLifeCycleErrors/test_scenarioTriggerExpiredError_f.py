"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerLifeCycleErrors.scenarioTriggerExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioTriggerExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioTriggerExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioTriggerExpiredError
    target = ScenarioTriggerTarget()
