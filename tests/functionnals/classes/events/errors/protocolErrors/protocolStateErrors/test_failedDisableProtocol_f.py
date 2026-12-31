"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolStateErrors.failedDisableProtocol import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDisableProtocol_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDisableProtocol

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDisableProtocol
    target = ProtocolTarget()