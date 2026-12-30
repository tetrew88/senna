"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceOperationEvents.protocolDeviceInformationChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolDeviceInformationChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolDeviceInformationChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolDeviceInformationChanged
    target = ProtocolDeviceTarget()