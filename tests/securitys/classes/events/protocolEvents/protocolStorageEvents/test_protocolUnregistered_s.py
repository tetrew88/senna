"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolStorageEvents.protocolUnregistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolUnregistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolUnregistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolUnregistered
    target = ProtocolTarget()