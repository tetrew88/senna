"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorAccessErrors.failedInspectProtocolMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInspectProtocolMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInspectProtocolMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInspectProtocolMonitor
    target = ProtocolMonitorTarget()
