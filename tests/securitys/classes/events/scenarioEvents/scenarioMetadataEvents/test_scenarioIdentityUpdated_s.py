"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioMetadataEvents.scenarioIdentityUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioIdentityUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioIdentityUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioIdentityUpdated
    target = ScenarioTarget()
