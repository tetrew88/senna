"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorStorageErrors.failedUnregisterProtocolMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnregisterProtocolMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnregisterProtocolMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnregisterProtocolMonitor
    target = ProtocolMonitorTarget()
