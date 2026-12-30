"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceLifeCycleErrors.failedUpdateProtocolDeviceTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateProtocolDeviceTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateProtocolDeviceTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateProtocolDeviceTimeToLive
    target = ProtocolDeviceTarget()