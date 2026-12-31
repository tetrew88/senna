"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolStorageEvents.protocolUnregistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolUnregistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolUnregistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolUnregistered
    target = ProtocolTarget()