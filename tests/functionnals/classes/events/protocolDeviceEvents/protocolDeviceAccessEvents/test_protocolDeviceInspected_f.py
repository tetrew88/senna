"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceAccessEvents.protocolDeviceInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolDeviceInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolDeviceInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolDeviceInspected
    target = ProtocolDeviceTarget()