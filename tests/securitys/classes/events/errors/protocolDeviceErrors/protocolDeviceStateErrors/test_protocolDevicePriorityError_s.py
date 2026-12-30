"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceStateErrors.protocolDevicePriorityError import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolDevicePriorityError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolDevicePriorityError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolDevicePriorityError
    target = ProtocolDeviceTarget()