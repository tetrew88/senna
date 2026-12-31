"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorTagsErrors.scenarioMonitorTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioMonitorTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioMonitorTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioMonitorTagsError
    target = ScenarioMonitorTarget()
