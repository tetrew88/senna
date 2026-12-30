"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceLifeCycleEvents.protocolDeviceUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolDeviceUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolDeviceUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolDeviceUpdated
    target = ProtocolDeviceTarget()