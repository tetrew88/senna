"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorStateErrors.scenarioMonitorActiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioMonitorActiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioMonitorActiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioMonitorActiveError
    target = ScenarioMonitorTarget()
