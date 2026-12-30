"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceStateErrors.failedUnlockProtocolDevice import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnlockProtocolDevice_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnlockProtocolDevice

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnlockProtocolDevice
    target = ProtocolDeviceTarget()