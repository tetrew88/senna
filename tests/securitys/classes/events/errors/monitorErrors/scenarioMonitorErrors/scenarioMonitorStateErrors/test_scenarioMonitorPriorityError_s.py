"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorStateErrors.scenarioMonitorPriorityError import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioMonitorPriorityError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioMonitorPriorityError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioMonitorPriorityError
    target = ScenarioMonitorTarget()
