"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorStorageEvents.scenarioMonitorLoaded import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioMonitorLoaded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioMonitorLoaded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioMonitorLoaded
    target = ScenarioMonitorTarget()
