"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceLifeCycleEvents.protocolDeviceUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolDeviceUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolDeviceUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolDeviceUpdated
    target = ProtocolDeviceTarget()