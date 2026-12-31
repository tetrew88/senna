"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionMetadataEvents.scenarioActionMetadataEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioActionMetadataEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioActionMetadataEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioActionMetadataEvent
    target = ScenarioActionTarget()
