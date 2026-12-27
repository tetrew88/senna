"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorLifeCycleErrors.monitorExpiredError import *
from tests.commons.commonTargetEventTests_s import *

class Test_monitorExpiredError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MonitorExpiredError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MonitorExpiredError
    target = MonitorTarget()
