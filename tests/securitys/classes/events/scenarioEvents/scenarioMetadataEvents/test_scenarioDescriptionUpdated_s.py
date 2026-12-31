"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioMetadataEvents.scenarioDescriptionUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioDescriptionUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioDescriptionUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioDescriptionUpdated
    target = ScenarioTarget()
