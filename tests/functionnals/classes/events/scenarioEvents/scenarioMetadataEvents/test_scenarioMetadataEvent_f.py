"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioMetadataEvents.scenarioMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioMetadataEvent
    target = ScenarioTarget()
