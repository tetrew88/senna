"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolStateEvents.protocolStateChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolStateChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolStateChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolStateChanged
    target = ProtocolTarget()