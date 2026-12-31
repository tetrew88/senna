"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorOperationErrors.failedStartProtocolMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedStartProtocolMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedStartProtocolMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedStartProtocolMonitor
    target = ProtocolMonitorTarget()
