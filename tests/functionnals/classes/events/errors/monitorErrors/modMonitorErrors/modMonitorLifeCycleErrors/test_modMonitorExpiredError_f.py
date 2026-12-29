"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorLifeCycleErrors.modMonitorExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_modMonitorExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModMonitorExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModMonitorExpiredError
    target = ModMonitorTarget()
