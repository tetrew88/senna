"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorLifeCycleErrors.scenarioMonitorExpiredError import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioMonitorExpiredError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioMonitorExpiredError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioMonitorExpiredError
    target = ScenarioMonitorTarget()
