"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolOperationEvents.protocolValueSent import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolValueSent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolValueSent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolValueSent
    target = ProtocolTarget()