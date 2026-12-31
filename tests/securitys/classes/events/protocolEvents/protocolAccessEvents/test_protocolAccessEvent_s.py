"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolAccessEvents.protocolAccessEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolAccessEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolAccessEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolAccessEvent
    target = ProtocolTarget()