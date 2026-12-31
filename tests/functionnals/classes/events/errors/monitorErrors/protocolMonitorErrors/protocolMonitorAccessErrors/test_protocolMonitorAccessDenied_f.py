"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorAccessErrors.protocolMonitorAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolMonitorAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolMonitorAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolMonitorAccessDenied
    target = ProtocolMonitorTarget()
