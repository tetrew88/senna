"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorTagsErrors.failedRemoveScenarioMonitorTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemoveScenarioMonitorTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemoveScenarioMonitorTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemoveScenarioMonitorTag
    target = ScenarioMonitorTarget()
