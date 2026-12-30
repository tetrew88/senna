"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceLifeCycleEvents.protocolDeviceCloned import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolDeviceCloned_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolDeviceCloned

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolDeviceCloned
    target = ProtocolDeviceTarget()