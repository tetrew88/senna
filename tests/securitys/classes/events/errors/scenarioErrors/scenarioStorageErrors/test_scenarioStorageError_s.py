"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioStorageErrors.scenarioStorageError import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioStorageError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioStorageError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioStorageError
    target = ScenarioTarget()
