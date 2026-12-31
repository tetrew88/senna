"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorStorageEvents.scenarioMonitorUnregistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioMonitorUnregistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioMonitorUnregistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioMonitorUnregistered
    target = ScenarioMonitorTarget()
