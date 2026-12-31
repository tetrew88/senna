"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorStateErrors.failedUnlockProtocolMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnlockProtocolMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnlockProtocolMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnlockProtocolMonitor
    target = ProtocolMonitorTarget()
