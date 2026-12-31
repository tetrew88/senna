"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorStateErrors.failedUnlockProtocolMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnlockProtocolMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnlockProtocolMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnlockProtocolMonitor
    target = ProtocolMonitorTarget()
