"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolStorageEvents.protocolStorageEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolStorageEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolStorageEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolStorageEvent
    target = ProtocolTarget()