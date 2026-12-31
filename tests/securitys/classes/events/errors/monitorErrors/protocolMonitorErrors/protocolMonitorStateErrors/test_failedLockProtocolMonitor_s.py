"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorStateErrors.failedLockProtocolMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLockProtocolMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLockProtocolMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLockProtocolMonitor
    target = ProtocolMonitorTarget()
