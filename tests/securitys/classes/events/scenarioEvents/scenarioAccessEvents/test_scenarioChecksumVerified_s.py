"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioAccessEvents.scenarioChecksumVerified import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioChecksumVerified_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioChecksumVerified

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioChecksumVerified
    target = ScenarioTarget()
