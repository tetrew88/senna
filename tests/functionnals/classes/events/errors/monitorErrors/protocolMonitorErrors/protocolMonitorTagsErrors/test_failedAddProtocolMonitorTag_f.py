"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorTagsErrors.failedAddProtocolMonitorTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddProtocolMonitorTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddProtocolMonitorTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddProtocolMonitorTag
    target = ProtocolMonitorTarget()
