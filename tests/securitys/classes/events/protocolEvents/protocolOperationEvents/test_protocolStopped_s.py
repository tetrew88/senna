"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolOperationEvents.protocolStopped import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolStopped_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolStopped

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolStopped
    target = ProtocolTarget()