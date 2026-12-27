"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorLifeCycleErrors.monitorExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_monitorExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MonitorExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MonitorExpiredError
    target = MonitorTarget()
