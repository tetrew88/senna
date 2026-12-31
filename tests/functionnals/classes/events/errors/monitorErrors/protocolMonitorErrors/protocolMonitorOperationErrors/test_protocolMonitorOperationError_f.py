"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorOperationErrors.protocolMonitorOperationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolMonitorOperationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolMonitorOperationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolMonitorOperationError
    target = ProtocolMonitorTarget()
