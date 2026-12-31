"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorStateErrors.protocolMonitorStateError import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolMonitorStateError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolMonitorStateError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolMonitorStateError
    target = ProtocolMonitorTarget()
