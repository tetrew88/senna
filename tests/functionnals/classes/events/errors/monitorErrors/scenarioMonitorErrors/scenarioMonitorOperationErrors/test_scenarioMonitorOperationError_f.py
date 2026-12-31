"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorOperationErrors.scenarioMonitorOperationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioMonitorOperationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioMonitorOperationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioMonitorOperationError
    target = ScenarioMonitorTarget()
