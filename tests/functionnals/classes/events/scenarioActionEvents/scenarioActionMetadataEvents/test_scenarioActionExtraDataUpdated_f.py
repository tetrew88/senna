"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionMetadataEvents.scenarioActionExtraDataUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioActionExtraDataUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioActionExtraDataUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioActionExtraDataUpdated
    target = ScenarioActionTarget()
