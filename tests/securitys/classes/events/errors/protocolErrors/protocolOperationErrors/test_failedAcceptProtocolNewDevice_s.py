"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolOperationErrors.failedAcceptProtocolNewDevice import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAcceptProtocolNewDevice_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAcceptProtocolNewDevice

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAcceptProtocolNewDevice
    target = ProtocolTarget()