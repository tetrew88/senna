"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolStorageErrors.failedRegisterProtocol import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRegisterProtocol_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRegisterProtocol

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRegisterProtocol
    target = ProtocolTarget()