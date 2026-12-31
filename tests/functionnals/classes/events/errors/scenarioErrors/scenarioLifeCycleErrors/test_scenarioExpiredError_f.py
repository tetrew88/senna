"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioLifeCycleErrors.scenarioExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioExpiredError
    target = ScenarioTarget()
