"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolOperationErrors.failedRefuseProtocolNewDevice import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRefuseProtocolNewDevice_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRefuseProtocolNewDevice

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRefuseProtocolNewDevice
    target = ProtocolTarget()