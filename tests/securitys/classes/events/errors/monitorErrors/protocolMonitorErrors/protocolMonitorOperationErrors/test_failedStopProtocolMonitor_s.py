"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorOperationErrors.failedStopProtocolMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedStopProtocolMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedStopProtocolMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedStopProtocolMonitor
    target = ProtocolMonitorTarget()
