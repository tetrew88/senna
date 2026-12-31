"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionMetadataEvents.scenarioActionSourceNameUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioActionSourceNameUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioActionSourceNameUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioActionSourceNameUpdated
    target = ScenarioActionTarget()
