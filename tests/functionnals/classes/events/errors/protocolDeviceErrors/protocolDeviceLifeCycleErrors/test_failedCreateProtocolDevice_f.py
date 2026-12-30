"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceLifeCycleErrors.failedCreateProtocolDevice import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreateProtocolDevice_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreateProtocolDevice

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreateProtocolDevice
    target = ProtocolDeviceTarget()