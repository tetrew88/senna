"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioMetadataEvents.scenarioMetadataEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioMetadataEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioMetadataEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioMetadataEvent
    target = ScenarioTarget()
