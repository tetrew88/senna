"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceLifeCycleErrors.failedCreateProtocolDevice import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCreateProtocolDevice_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCreateProtocolDevice

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCreateProtocolDevice
    target = ProtocolDeviceTarget()