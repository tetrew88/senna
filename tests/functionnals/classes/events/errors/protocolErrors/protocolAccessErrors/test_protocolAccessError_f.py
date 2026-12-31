"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolAccessErrors.protocolAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolAccessError
    target = ProtocolTarget()