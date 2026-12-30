"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceError import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolDeviceError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolDeviceError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolDeviceError
    target = ProtocolDeviceTarget()