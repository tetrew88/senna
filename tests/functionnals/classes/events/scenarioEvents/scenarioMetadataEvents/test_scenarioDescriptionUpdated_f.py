"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioMetadataEvents.scenarioDescriptionUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioDescriptionUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioDescriptionUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioDescriptionUpdated
    target = ScenarioTarget()
