"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolEvent
    target = ProtocolTarget()