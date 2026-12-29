"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorSerializationErrors.failedSerializeUserMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSerializeUserMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSerializeUserMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSerializeUserMonitor
    target = UserMonitorTarget()
