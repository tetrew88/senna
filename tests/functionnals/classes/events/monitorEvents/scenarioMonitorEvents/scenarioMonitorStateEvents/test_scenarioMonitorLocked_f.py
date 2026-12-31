"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorStateEvents.scenarioMonitorLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioMonitorLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioMonitorLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioMonitorLocked
    target = ScenarioMonitorTarget()
