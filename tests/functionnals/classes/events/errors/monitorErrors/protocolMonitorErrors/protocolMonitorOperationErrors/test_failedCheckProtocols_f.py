"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorOperationErrors.failedCheckProtocols import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckProtocols_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckProtocols

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckProtocols
    target = ProtocolMonitorTarget()
