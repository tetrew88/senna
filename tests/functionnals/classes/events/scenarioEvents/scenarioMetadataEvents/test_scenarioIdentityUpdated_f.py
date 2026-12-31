"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioMetadataEvents.scenarioIdentityUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioIdentityUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioIdentityUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioIdentityUpdated
    target = ScenarioTarget()
