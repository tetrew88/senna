"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioLifeCycleErrors.failedCreateScenario import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreateScenario_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreateScenario

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreateScenario
    target = ScenarioTarget()
