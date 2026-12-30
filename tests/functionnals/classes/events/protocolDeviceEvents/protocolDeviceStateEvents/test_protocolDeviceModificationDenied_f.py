"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceStateEvents.protocolDeviceModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolDeviceModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolDeviceModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolDeviceModificationDenied
    target = ProtocolDeviceTarget()