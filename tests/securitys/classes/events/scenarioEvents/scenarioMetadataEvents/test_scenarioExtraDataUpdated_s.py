"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioMetadataEvents.scenarioExtraDataUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioExtraDataUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioExtraDataUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioExtraDataUpdated
    target = ScenarioTarget()
