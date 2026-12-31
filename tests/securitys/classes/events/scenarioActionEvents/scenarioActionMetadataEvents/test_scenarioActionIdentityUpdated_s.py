"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionMetadataEvents.scenarioActionIdentityUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioActionIdentityUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioActionIdentityUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioActionIdentityUpdated
    target = ScenarioActionTarget()
