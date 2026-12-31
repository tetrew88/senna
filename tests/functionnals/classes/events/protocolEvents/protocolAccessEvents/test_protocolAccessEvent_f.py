"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolAccessEvents.protocolAccessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolAccessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolAccessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolAccessEvent
    target = ProtocolTarget()