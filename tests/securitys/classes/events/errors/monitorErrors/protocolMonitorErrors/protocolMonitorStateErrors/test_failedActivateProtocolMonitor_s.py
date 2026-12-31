"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorStateErrors.failedActivateProtocolMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedActivateProtocolMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedActivateProtocolMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedActivateProtocolMonitor
    target = ProtocolMonitorTarget()
