"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorStateEvents.scenarioMonitorUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioMonitorUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioMonitorUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioMonitorUnlocked
    target = ScenarioMonitorTarget()
