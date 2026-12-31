"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioMetadataEvents.scenarioExtraDataUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioExtraDataUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioExtraDataUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioExtraDataUpdated
    target = ScenarioTarget()
