"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolStateErrors.protocolInactiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolInactiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolInactiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolInactiveError
    target = ProtocolTarget()