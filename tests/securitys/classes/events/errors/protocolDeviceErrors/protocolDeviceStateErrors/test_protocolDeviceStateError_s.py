"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceStateErrors.protocolDeviceStateError import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolDeviceStateError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolDeviceStateError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolDeviceStateError
    target = ProtocolDeviceTarget()