"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorStateErrors.failedChangeUserMonitorPriority import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeUserMonitorPriority_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeUserMonitorPriority

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeUserMonitorPriority
    target = UserMonitorTarget()
