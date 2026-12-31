"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorStorageErrors.failedLoadProtocolMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLoadProtocolMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLoadProtocolMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLoadProtocolMonitor
    target = ProtocolMonitorTarget()
