"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorOperationErrors.scenarioMonitorOperationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioMonitorOperationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioMonitorOperationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioMonitorOperationError
    target = ScenarioMonitorTarget()
