"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionMetadataEvents.scenarioActionSourceNameUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioActionSourceNameUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioActionSourceNameUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioActionSourceNameUpdated
    target = ScenarioActionTarget()
