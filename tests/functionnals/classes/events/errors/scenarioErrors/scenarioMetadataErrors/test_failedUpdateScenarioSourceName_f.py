"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioMetadataErrors.failedUpdateScenarioSourceName import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateScenarioSourceName_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateScenarioSourceName

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateScenarioSourceName
    target = ScenarioTarget()
