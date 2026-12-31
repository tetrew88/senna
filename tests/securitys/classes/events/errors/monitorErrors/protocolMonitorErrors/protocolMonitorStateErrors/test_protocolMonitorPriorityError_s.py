"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorStateErrors.protocolMonitorPriorityError import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolMonitorPriorityError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolMonitorPriorityError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolMonitorPriorityError
    target = ProtocolMonitorTarget()
