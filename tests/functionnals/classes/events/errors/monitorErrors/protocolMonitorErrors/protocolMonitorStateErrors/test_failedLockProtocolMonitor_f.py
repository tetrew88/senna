"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorStateErrors.failedLockProtocolMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLockProtocolMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLockProtocolMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLockProtocolMonitor
    target = ProtocolMonitorTarget()
