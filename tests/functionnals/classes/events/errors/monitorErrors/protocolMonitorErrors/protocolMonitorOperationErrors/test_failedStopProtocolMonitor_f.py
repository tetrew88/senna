"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorOperationErrors.failedStopProtocolMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedStopProtocolMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedStopProtocolMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedStopProtocolMonitor
    target = ProtocolMonitorTarget()
