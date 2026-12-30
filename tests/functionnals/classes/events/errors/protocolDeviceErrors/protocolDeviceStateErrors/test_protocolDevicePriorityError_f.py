"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceStateErrors.protocolDevicePriorityError import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolDevicePriorityError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolDevicePriorityError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolDevicePriorityError
    target = ProtocolDeviceTarget()