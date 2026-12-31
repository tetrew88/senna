"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorStateErrors.scenarioMonitorPriorityError import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioMonitorPriorityError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioMonitorPriorityError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioMonitorPriorityError
    target = ScenarioMonitorTarget()
