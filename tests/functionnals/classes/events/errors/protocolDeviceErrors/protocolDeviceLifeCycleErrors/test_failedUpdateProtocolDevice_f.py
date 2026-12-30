"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceLifeCycleErrors.failedUpdateProtocolDevice import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateProtocolDevice_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateProtocolDevice

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateProtocolDevice
    target = ProtocolDeviceTarget()