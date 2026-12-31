"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorStorageErrors.failedLoadProtocolMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLoadProtocolMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLoadProtocolMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLoadProtocolMonitor
    target = ProtocolMonitorTarget()
