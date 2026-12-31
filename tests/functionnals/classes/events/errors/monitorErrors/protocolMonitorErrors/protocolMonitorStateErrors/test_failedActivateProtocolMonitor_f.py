"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorStateErrors.failedActivateProtocolMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedActivateProtocolMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedActivateProtocolMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedActivateProtocolMonitor
    target = ProtocolMonitorTarget()
