"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorOperationErrors.failedStartProtocolMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedStartProtocolMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedStartProtocolMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedStartProtocolMonitor
    target = ProtocolMonitorTarget()
