"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorSerializationErrors.protocolMonitorSerializationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolMonitorSerializationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolMonitorSerializationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolMonitorSerializationError
    target = ProtocolMonitorTarget()
