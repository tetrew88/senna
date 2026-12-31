"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolSerializationEvents.protocolSerialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolSerialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolSerialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolSerialized
    target = ProtocolTarget()