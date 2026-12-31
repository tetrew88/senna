"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolOperationEvents.protocolReconnected import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolReconnected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolReconnected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolReconnected
    target = ProtocolTarget()