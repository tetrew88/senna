"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceLifeCycleEvents.protocolDeviceInitialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolDeviceInitialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolDeviceInitialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolDeviceInitialized
    target = ProtocolDeviceTarget()