"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioAccessEvents.scenarioChecksumVerified import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioChecksumVerified_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioChecksumVerified

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioChecksumVerified
    target = ScenarioTarget()
