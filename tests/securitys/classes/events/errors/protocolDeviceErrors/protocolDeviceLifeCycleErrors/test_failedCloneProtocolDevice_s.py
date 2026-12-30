"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceLifeCycleErrors.failedCloneProtocolDevice import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCloneProtocolDevice_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCloneProtocolDevice

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCloneProtocolDevice
    target = ProtocolDeviceTarget()