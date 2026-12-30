"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceStateErrors.failedActivateProtocolDevice import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedActivateProtocolDevice_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedActivateProtocolDevice

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedActivateProtocolDevice
    target = ProtocolDeviceTarget()