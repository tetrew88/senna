"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioSerializationErrors.failedSerializeScenario import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSerializeScenario_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSerializeScenario

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSerializeScenario
    target = ScenarioTarget()
