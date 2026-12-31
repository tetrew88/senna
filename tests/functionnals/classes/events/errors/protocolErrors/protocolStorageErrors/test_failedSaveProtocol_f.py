"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolStorageErrors.failedSaveProtocol import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSaveProtocol_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSaveProtocol

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSaveProtocol
    target = ProtocolTarget()