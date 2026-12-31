"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioOperationErrors.failedStartScenario import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedStartScenario_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedStartScenario

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedStartScenario
    target = ScenarioTarget()
