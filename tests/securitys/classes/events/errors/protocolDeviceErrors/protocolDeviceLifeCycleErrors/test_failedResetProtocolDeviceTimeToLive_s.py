"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceLifeCycleErrors.failedResetProtocolDeviceTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResetProtocolDeviceTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResetProtocolDeviceTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResetProtocolDeviceTimeToLive
    target = ProtocolDeviceTarget()