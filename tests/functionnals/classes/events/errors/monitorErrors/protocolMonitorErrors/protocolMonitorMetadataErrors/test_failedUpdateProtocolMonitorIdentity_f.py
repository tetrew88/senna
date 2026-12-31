"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorMetadataErrors.failedUpdateProtocolMonitorIdentity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateProtocolMonitorIdentity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateProtocolMonitorIdentity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateProtocolMonitorIdentity
    target = ProtocolMonitorTarget()
