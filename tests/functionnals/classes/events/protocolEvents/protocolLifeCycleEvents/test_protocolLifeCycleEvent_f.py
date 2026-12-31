"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolLifeCycleEvents.protocolLifeCycleEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolLifeCycleEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolLifeCycleEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolLifeCycleEvent
    target = ProtocolTarget()