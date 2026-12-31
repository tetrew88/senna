"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorStorageErrors.protocolMonitorStorageError import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolMonitorStorageError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolMonitorStorageError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolMonitorStorageError
    target = ProtocolMonitorTarget()
