"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioMetadataEvents.scenarioSourceNameUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioSourceNameUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioSourceNameUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioSourceNameUpdated
    target = ScenarioTarget()
