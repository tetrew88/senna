"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorStorageErrors.failedRegisterProtocolMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRegisterProtocolMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRegisterProtocolMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRegisterProtocolMonitor
    target = ProtocolMonitorTarget()
