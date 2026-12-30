"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceStateErrors.protocolDeviceActiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolDeviceActiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolDeviceActiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolDeviceActiveError
    target = ProtocolDeviceTarget()