"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorLifeCycleErrors.failedInitializeProtocolMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInitializeProtocolMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInitializeProtocolMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInitializeProtocolMonitor
    target = ProtocolMonitorTarget()
