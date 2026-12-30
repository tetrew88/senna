"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceStateErrors.protocolDeviceInactiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolDeviceInactiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolDeviceInactiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolDeviceInactiveError
    target = ProtocolDeviceTarget()