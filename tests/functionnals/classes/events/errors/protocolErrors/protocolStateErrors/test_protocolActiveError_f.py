"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolStateErrors.protocolActiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolActiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolActiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolActiveError
    target = ProtocolTarget()