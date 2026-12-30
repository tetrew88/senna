"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceLifeCycleErrors.failedResetProtocolDeviceTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResetProtocolDeviceTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResetProtocolDeviceTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedResetProtocolDeviceTimeToLive
    target = ProtocolDeviceTarget()