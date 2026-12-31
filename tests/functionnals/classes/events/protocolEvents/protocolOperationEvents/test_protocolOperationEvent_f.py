"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolOperationEvents.protocolOperationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolOperationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolOperationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolOperationEvent
    target = ProtocolTarget()