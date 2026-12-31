"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolSerializationEvents.protocolDeserialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolDeserialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolDeserialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolDeserialized
    target = ProtocolTarget()