"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceOperationErrors.failedLinkProtocolDevice import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLinkProtocolDevice_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLinkProtocolDevice

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLinkProtocolDevice
    target = ProtocolDeviceTarget()