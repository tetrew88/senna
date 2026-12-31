"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorError import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolMonitorError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolMonitorError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolMonitorError
    target = ProtocolMonitorTarget()
