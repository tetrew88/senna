"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorOperationEvents.scenarioMonitorStarted import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioMonitorStarted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioMonitorStarted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioMonitorStarted
    target = ScenarioMonitorTarget()
