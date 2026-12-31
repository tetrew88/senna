"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorStorageErrors.protocolMonitorStorageError import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolMonitorStorageError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolMonitorStorageError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolMonitorStorageError
    target = ProtocolMonitorTarget()
