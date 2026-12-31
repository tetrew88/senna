"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioSerializationErrors.failedDeserializeScenario import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeserializeScenario_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeserializeScenario

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeserializeScenario
    target = ScenarioTarget()
