"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolStorageErrors.failedUnregisterProtocol import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnregisterProtocol_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnregisterProtocol

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnregisterProtocol
    target = ProtocolTarget()