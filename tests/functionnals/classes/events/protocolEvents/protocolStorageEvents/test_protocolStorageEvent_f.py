"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolStorageEvents.protocolStorageEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolStorageEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolStorageEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolStorageEvent
    target = ProtocolTarget()