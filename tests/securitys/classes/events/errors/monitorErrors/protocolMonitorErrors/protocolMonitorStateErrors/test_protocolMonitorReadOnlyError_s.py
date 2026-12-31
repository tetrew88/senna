"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorStateErrors.protocolMonitorReadOnlyError import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolMonitorReadOnlyError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolMonitorReadOnlyError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolMonitorReadOnlyError
    target = ProtocolMonitorTarget()
