"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolError import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolError
    target = ProtocolTarget()