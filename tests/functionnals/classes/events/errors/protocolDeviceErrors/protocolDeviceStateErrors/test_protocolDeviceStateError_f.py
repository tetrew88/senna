"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceStateErrors.protocolDeviceStateError import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolDeviceStateError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolDeviceStateError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolDeviceStateError
    target = ProtocolDeviceTarget()