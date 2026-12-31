"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorStateErrors.protocolMonitorReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolMonitorReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolMonitorReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolMonitorReadOnlyError
    target = ProtocolMonitorTarget()
