"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolStateErrors.failedActivateProtocol import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedActivateProtocol_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedActivateProtocol

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedActivateProtocol
    target = ProtocolTarget()