"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionMetadataEvents.scenarioActionExtraDataUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioActionExtraDataUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioActionExtraDataUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioActionExtraDataUpdated
    target = ScenarioActionTarget()
