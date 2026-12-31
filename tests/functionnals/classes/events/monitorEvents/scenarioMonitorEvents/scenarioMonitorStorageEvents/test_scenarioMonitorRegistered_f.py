"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorStorageEvents.scenarioMonitorRegistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioMonitorRegistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioMonitorRegistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioMonitorRegistered
    target = ScenarioMonitorTarget()
