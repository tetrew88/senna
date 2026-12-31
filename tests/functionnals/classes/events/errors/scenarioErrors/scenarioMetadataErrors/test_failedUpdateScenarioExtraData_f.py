"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioMetadataErrors.failedUpdateScenarioExtraData import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateScenarioExtraData_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateScenarioExtraData

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateScenarioExtraData
    target = ScenarioTarget()
