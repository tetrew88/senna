"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorStorageErrors.failedSaveProtocolMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSaveProtocolMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSaveProtocolMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSaveProtocolMonitor
    target = ProtocolMonitorTarget()
