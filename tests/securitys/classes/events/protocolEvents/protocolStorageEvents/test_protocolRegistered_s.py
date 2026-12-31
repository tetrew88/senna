"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolStorageEvents.protocolRegistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolRegistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolRegistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolRegistered
    target = ProtocolTarget()