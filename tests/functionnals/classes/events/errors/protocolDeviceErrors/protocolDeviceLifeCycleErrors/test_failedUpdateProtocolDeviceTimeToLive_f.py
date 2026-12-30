"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceLifeCycleErrors.failedUpdateProtocolDeviceTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateProtocolDeviceTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateProtocolDeviceTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateProtocolDeviceTimeToLive
    target = ProtocolDeviceTarget()