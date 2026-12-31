"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorLifeCycleErrors.failedUpdateProtocolMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateProtocolMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateProtocolMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateProtocolMonitor
    target = ProtocolMonitorTarget()
