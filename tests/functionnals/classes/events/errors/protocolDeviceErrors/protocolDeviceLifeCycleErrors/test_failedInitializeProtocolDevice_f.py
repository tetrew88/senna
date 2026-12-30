"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceLifeCycleErrors.failedInitializeProtocolDevice import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInitializeProtocolDevice_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInitializeProtocolDevice

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInitializeProtocolDevice
    target = ProtocolDeviceTarget()