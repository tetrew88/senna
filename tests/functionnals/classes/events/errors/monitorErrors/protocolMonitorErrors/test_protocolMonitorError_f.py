"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorError import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolMonitorError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolMonitorError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolMonitorError
    target = ProtocolMonitorTarget()
