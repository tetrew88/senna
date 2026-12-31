"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorStateErrors.protocolMonitorInactiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolMonitorInactiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolMonitorInactiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolMonitorInactiveError
    target = ProtocolMonitorTarget()
