"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioLifeCycleErrors.failedInitializeScenario import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInitializeScenario_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInitializeScenario

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInitializeScenario
    target = ScenarioTarget()
