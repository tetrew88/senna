"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolEvent
    target = ProtocolTarget()