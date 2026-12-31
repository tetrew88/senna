"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorStorageErrors.failedRegisterProtocolMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRegisterProtocolMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRegisterProtocolMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRegisterProtocolMonitor
    target = ProtocolMonitorTarget()
