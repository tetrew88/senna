"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceLifeCycleEvents.protocolDeviceLifeCycleEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolDeviceLifeCycleEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolDeviceLifeCycleEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolDeviceLifeCycleEvent
    target = ProtocolDeviceTarget()