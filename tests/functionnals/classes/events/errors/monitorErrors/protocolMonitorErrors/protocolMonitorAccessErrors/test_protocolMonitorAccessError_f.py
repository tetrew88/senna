"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorAccessErrors.protocolMonitorAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolMonitorAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolMonitorAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolMonitorAccessError
    target = ProtocolMonitorTarget()
