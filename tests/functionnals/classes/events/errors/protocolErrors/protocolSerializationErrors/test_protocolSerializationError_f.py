"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolSerializationErrors.protocolSerializationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolSerializationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolSerializationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolSerializationError
    target = ProtocolTarget()