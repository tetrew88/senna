"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioLifeCycleErrors.scenarioLifeCycleError import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioLifeCycleError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioLifeCycleError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioLifeCycleError
    target = ScenarioTarget()
