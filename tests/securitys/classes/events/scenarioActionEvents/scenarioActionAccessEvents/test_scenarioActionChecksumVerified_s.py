"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionAccessEvents.scenarioActionChecksumVerified import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioActionChecksumVerified_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioActionChecksumVerified

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioActionChecksumVerified
    target = ScenarioActionTarget()
