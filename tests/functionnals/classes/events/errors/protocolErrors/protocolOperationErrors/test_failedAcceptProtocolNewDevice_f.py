"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolOperationErrors.failedAcceptProtocolNewDevice import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAcceptProtocolNewDevice_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAcceptProtocolNewDevice

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAcceptProtocolNewDevice
    target = ProtocolTarget()