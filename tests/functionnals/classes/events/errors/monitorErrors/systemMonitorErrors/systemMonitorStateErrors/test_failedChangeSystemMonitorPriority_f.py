"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorStateErrors.failedChangeSystemMonitorPriority import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeSystemMonitorPriority_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeSystemMonitorPriority

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeSystemMonitorPriority
    target = SystemMonitorTarget()
