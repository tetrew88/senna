"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolStateEvents.protocolStateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolStateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolStateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolStateEvent
    target = ProtocolTarget()