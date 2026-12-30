"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceOperationErrors.protocolDeviceOperationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolDeviceOperationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolDeviceOperationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolDeviceOperationError
    target = ProtocolDeviceTarget()