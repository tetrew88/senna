"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolStorageEvents.protocolLoaded import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolLoaded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolLoaded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolLoaded
    target = ProtocolTarget()