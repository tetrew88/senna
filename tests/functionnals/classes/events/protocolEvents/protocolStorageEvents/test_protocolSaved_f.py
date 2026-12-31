"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolStorageEvents.protocolSaved import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolSaved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolSaved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolSaved
    target = ProtocolTarget()