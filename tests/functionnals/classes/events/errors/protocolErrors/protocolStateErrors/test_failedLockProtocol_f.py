"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolStateErrors.failedLockProtocol import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLockProtocol_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLockProtocol

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLockProtocol
    target = ProtocolTarget()