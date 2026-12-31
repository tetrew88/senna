"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolAccessErrors.protocolAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolAccessDenied
    target = ProtocolTarget()