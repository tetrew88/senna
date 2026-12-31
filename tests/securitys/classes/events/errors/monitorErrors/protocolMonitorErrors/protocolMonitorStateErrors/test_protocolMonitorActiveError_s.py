"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorStateErrors.protocolMonitorActiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolMonitorActiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolMonitorActiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolMonitorActiveError
    target = ProtocolMonitorTarget()
