"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorLifeCycleErrors.scenarioMonitorLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioMonitorLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioMonitorLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioMonitorLifeCycleError
    target = ScenarioMonitorTarget()
