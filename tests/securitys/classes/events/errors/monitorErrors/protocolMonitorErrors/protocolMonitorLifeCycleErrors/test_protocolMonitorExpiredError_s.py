"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorLifeCycleErrors.protocolMonitorExpiredError import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolMonitorExpiredError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolMonitorExpiredError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolMonitorExpiredError
    target = ProtocolMonitorTarget()
