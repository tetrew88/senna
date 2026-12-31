"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorLifeCycleErrors.protocolMonitorLifeCycleError import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolMonitorLifeCycleError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolMonitorLifeCycleError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolMonitorLifeCycleError
    target = ProtocolMonitorTarget()
