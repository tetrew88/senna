"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceLifeCycleEvents.protocolDeviceLifeCycleEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolDeviceLifeCycleEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolDeviceLifeCycleEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolDeviceLifeCycleEvent
    target = ProtocolDeviceTarget()