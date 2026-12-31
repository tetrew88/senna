"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioLifeCycleErrors.scenarioLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioLifeCycleError
    target = ScenarioTarget()
