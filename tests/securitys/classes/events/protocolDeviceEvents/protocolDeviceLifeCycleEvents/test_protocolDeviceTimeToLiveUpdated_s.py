"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceLifeCycleEvents.protocolDeviceTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolDeviceTimeToLiveUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolDeviceTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolDeviceTimeToLiveUpdated
    target = ProtocolDeviceTarget()