"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorSerializationErrors.failedDeserializeUserMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeserializeUserMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeserializeUserMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeserializeUserMonitor
    target = UserMonitorTarget()
