"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorTagsErrors.failedAddScenarioMonitorTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddScenarioMonitorTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddScenarioMonitorTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddScenarioMonitorTag
    target = ScenarioMonitorTarget()
