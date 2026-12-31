"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioLifeCycleErrors.failedUpdateScenario import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateScenario_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateScenario

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateScenario
    target = ScenarioTarget()
