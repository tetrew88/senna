"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorLifeCycleErrors.protocolMonitorExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolMonitorExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolMonitorExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolMonitorExpiredError
    target = ProtocolMonitorTarget()
