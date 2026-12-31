"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolStorageEvents.protocolSaved import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolSaved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolSaved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolSaved
    target = ProtocolTarget()