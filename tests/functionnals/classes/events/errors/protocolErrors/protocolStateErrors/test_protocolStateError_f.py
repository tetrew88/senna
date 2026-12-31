"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolStateErrors.protocolStateError import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolStateError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolStateError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolStateError
    target = ProtocolTarget()