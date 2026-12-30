"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceOperationErrors.protocolDeviceOperationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolDeviceOperationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolDeviceOperationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolDeviceOperationError
    target = ProtocolDeviceTarget()