"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorStateErrors.protocolMonitorStateError import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolMonitorStateError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolMonitorStateError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolMonitorStateError
    target = ProtocolMonitorTarget()
