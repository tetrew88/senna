"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorStateErrors.protocolMonitorUnlockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolMonitorUnlockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolMonitorUnlockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolMonitorUnlockedError
    target = ProtocolMonitorTarget()
