"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolStateErrors.protocolUnlockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolUnlockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolUnlockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolUnlockedError
    target = ProtocolTarget()