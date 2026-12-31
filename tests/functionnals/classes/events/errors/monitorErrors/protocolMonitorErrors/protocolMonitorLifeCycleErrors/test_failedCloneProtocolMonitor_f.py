"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorLifeCycleErrors.failedCloneProtocolMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCloneProtocolMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCloneProtocolMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCloneProtocolMonitor
    target = ProtocolMonitorTarget()
