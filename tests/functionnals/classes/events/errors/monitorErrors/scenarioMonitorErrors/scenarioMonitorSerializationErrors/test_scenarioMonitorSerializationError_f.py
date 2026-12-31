"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorSerializationErrors.scenarioMonitorSerializationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioMonitorSerializationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioMonitorSerializationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioMonitorSerializationError
    target = ScenarioMonitorTarget()
