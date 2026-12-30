"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceLifeCycleErrors.failedUpdateProtocolDevice import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateProtocolDevice_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateProtocolDevice

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateProtocolDevice
    target = ProtocolDeviceTarget()