"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorStateErrors.protocolMonitorPriorityError import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolMonitorPriorityError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolMonitorPriorityError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolMonitorPriorityError
    target = ProtocolMonitorTarget()
