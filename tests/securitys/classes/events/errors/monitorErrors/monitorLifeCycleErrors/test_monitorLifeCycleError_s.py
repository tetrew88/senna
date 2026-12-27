"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorLifeCycleErrors.monitorLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_monitorLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MonitorLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MonitorLifeCycleError
    target = MonitorTarget()
