"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioStateEvents.scenarioModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioModificationDenied
    target = ScenarioTarget()
