"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorStateErrors.protocolMonitorActiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolMonitorActiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolMonitorActiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolMonitorActiveError
    target = ProtocolMonitorTarget()
