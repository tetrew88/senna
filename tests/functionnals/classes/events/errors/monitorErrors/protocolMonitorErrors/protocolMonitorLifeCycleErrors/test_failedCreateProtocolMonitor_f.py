"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorLifeCycleErrors.failedCreateProtocolMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreateProtocolMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreateProtocolMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreateProtocolMonitor
    target = ProtocolMonitorTarget()
