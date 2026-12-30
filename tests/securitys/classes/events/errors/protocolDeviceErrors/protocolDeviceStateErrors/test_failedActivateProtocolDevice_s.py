"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceStateErrors.failedActivateProtocolDevice import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedActivateProtocolDevice_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedActivateProtocolDevice

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedActivateProtocolDevice
    target = ProtocolDeviceTarget()