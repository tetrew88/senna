"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolLifeCycleEvents.protocolLifeCycleEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolLifeCycleEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolLifeCycleEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolLifeCycleEvent
    target = ProtocolTarget()