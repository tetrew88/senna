"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceLifeCycleErrors.failedCloneProtocolDevice import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCloneProtocolDevice_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCloneProtocolDevice

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCloneProtocolDevice
    target = ProtocolDeviceTarget()