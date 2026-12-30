"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceLifeCycleErrors.failedInitializeProtocolDevice import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInitializeProtocolDevice_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInitializeProtocolDevice

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInitializeProtocolDevice
    target = ProtocolDeviceTarget()