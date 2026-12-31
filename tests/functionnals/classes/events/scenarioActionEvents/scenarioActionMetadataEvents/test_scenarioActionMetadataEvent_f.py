"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionMetadataEvents.scenarioActionMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioActionMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioActionMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioActionMetadataEvent
    target = ScenarioActionTarget()
