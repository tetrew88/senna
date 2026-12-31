"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolStateErrors.failedUnlockProtocol import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnlockProtocol_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnlockProtocol

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnlockProtocol
    target = ProtocolTarget()