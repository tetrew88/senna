"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolStorageErrors.failedLoadProtocol import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLoadProtocol_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLoadProtocol

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLoadProtocol
    target = ProtocolTarget()