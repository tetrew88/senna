"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionMetadataEvents.scenarioActionDescriptionUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioActionDescriptionUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioActionDescriptionUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioActionDescriptionUpdated
    target = ScenarioActionTarget()
