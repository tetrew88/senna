"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceOperationErrors.failedUnlinkProtocolDevice import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnlinkProtocolDevice_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnlinkProtocolDevice

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnlinkProtocolDevice
    target = ProtocolDeviceTarget()