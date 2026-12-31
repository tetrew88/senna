"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorSerializationErrors.protocolMonitorSerializationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolMonitorSerializationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolMonitorSerializationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolMonitorSerializationError
    target = ProtocolMonitorTarget()
