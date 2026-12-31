"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorStateErrors.failedChangeProtocolMonitorPriority import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeProtocolMonitorPriority_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeProtocolMonitorPriority

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeProtocolMonitorPriority
    target = ProtocolMonitorTarget()
