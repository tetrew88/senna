"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceLifeCycleEvents.protocolDeviceExpired import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolDeviceExpired_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolDeviceExpired

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolDeviceExpired
    target = ProtocolDeviceTarget()