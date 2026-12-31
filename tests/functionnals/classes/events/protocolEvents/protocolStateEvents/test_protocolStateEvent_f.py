"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolStateEvents.protocolStateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolStateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolStateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolStateEvent
    target = ProtocolTarget()