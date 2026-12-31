"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorLifeCycleErrors.protocolMonitorLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolMonitorLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolMonitorLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolMonitorLifeCycleError
    target = ProtocolMonitorTarget()
