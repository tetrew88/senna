"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolOperationEvents.protocolOperationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolOperationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolOperationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolOperationEvent
    target = ProtocolTarget()