"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorStateErrors.failedDisableProtocolMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDisableProtocolMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDisableProtocolMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDisableProtocolMonitor
    target = ProtocolMonitorTarget()
