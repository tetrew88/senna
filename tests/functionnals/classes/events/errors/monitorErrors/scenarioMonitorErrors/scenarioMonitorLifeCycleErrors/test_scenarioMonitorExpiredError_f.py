"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorLifeCycleErrors.scenarioMonitorExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioMonitorExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioMonitorExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioMonitorExpiredError
    target = ScenarioMonitorTarget()
