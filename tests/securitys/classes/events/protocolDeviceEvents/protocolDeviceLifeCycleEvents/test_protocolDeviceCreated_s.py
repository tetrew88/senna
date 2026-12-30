"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceLifeCycleEvents.protocolDeviceCreated import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolDeviceCreated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolDeviceCreated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolDeviceCreated
    target = ProtocolDeviceTarget()