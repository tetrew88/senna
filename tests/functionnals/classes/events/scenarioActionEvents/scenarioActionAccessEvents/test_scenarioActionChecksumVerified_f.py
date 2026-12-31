"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionAccessEvents.scenarioActionChecksumVerified import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioActionChecksumVerified_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioActionChecksumVerified

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioActionChecksumVerified
    target = ScenarioActionTarget()
