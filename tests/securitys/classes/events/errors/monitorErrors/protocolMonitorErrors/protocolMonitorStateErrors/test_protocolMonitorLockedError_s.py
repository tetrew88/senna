"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorStateErrors.protocolMonitorLockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolMonitorLockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolMonitorLockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolMonitorLockedError
    target = ProtocolMonitorTarget()
