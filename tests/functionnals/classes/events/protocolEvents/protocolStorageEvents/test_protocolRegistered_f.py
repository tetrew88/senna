"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolStorageEvents.protocolRegistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolRegistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolRegistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolRegistered
    target = ProtocolTarget()