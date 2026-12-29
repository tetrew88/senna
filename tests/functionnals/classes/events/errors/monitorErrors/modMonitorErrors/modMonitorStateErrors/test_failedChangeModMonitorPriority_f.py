"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorStateErrors.failedChangeModMonitorPriority import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeModMonitorPriority_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeModMonitorPriority

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeModMonitorPriority
    target = ModMonitorTarget()
