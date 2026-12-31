"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolOperationEvents.protocolStarted import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolStarted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolStarted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolStarted
    target = ProtocolTarget()