"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerLifeCycleErrors.scenarioTriggerLifeCycleError import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioTriggerLifeCycleError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioTriggerLifeCycleError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioTriggerLifeCycleError
    target = ScenarioTriggerTarget()
