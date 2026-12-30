"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceStateErrors.failedChangeProtocolDeviceState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeProtocolDeviceState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeProtocolDeviceState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeProtocolDeviceState
    target = ProtocolDeviceTarget()