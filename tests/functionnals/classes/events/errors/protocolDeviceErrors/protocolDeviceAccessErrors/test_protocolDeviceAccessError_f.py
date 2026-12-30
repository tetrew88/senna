"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceAccessErrors.protocolDeviceAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolDeviceAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolDeviceAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolDeviceAccessError
    target = ProtocolDeviceTarget()