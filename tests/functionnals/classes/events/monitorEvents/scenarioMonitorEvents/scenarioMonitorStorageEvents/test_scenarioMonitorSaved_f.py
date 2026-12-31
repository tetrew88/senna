"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorStorageEvents.scenarioMonitorSaved import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioMonitorSaved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioMonitorSaved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioMonitorSaved
    target = ScenarioMonitorTarget()
