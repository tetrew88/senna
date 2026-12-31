"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionStateEvents.scenarioActionModificationDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioActionModificationDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioActionModificationDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioActionModificationDenied
    target = ScenarioActionTarget()
