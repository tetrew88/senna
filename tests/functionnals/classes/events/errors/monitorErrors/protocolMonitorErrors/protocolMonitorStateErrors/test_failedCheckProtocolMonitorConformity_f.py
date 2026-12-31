"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorStateErrors.failedCheckProtocolMonitorConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckProtocolMonitorConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckProtocolMonitorConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckProtocolMonitorConformity
    target = ProtocolMonitorTarget()
