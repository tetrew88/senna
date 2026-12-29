"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorSerializationErrors.failedSerializeUserMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializeUserMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializeUserMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializeUserMonitor
    target = UserMonitorTarget()
