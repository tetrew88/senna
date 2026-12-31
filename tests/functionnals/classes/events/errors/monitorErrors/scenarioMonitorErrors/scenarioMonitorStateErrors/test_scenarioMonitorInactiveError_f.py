"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorStateErrors.scenarioMonitorInactiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioMonitorInactiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioMonitorInactiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioMonitorInactiveError
    target = ScenarioMonitorTarget()
