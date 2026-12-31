"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorStateErrors.protocolMonitorLockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolMonitorLockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolMonitorLockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolMonitorLockedError
    target = ProtocolMonitorTarget()
