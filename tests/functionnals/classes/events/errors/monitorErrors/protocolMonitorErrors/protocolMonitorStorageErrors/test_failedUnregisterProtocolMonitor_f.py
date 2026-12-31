"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorStorageErrors.failedUnregisterProtocolMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnregisterProtocolMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnregisterProtocolMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnregisterProtocolMonitor
    target = ProtocolMonitorTarget()
