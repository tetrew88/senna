"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorTagsErrors.failedRemoveProtocolMonitorTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveProtocolMonitorTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveProtocolMonitorTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveProtocolMonitorTag
    target = ProtocolMonitorTarget()
