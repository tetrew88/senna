"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionLifeCycleErrors.scenarioActionExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioActionExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioActionExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioActionExpiredError
    target = ScenarioActionTarget()
