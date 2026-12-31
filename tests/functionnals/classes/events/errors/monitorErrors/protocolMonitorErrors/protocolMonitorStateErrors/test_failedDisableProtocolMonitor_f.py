"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorStateErrors.failedDisableProtocolMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDisableProtocolMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDisableProtocolMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDisableProtocolMonitor
    target = ProtocolMonitorTarget()
