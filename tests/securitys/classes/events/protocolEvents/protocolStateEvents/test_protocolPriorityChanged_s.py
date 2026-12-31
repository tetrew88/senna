"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolStateEvents.protocolPriorityChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolPriorityChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolPriorityChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolPriorityChanged
    target = ProtocolTarget()