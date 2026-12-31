"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioStateEvents.scenarioModificationDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioModificationDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioModificationDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioModificationDenied
    target = ScenarioTarget()
