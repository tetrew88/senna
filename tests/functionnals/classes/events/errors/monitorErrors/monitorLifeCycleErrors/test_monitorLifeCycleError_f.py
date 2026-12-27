"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorLifeCycleErrors.monitorLifeCycleError import *
from tests.commons.commonTargetEventTests_f import *

class Test_monitorLifeCycleError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MonitorLifeCycleError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MonitorLifeCycleError
    target = MonitorTarget()
