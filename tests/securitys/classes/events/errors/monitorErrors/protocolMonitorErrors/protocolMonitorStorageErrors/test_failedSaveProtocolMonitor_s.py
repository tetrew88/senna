"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorStorageErrors.failedSaveProtocolMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSaveProtocolMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSaveProtocolMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSaveProtocolMonitor
    target = ProtocolMonitorTarget()
