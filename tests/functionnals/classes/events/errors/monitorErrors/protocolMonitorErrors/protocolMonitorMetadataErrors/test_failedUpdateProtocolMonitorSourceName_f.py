"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorMetadataErrors.failedUpdateProtocolMonitorSourceName import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateProtocolMonitorSourceName_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateProtocolMonitorSourceName

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateProtocolMonitorSourceName
    target = ProtocolMonitorTarget()
