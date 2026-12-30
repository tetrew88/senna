"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceOperationEvents.protocolDeviceLinked import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolDeviceLinked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolDeviceLinked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolDeviceLinked
    target = ProtocolDeviceTarget()