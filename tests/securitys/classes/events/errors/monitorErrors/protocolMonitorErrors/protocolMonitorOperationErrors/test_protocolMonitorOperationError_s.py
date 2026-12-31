"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorOperationErrors.protocolMonitorOperationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolMonitorOperationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolMonitorOperationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolMonitorOperationError
    target = ProtocolMonitorTarget()
