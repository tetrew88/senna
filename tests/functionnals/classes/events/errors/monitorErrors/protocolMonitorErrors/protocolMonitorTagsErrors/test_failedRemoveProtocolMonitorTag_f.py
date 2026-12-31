"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorTagsErrors.failedRemoveProtocolMonitorTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemoveProtocolMonitorTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemoveProtocolMonitorTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemoveProtocolMonitorTag
    target = ProtocolMonitorTarget()
