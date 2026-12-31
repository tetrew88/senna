"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionMetadataEvents.scenarioActionDescriptionUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioActionDescriptionUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioActionDescriptionUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioActionDescriptionUpdated
    target = ScenarioActionTarget()
