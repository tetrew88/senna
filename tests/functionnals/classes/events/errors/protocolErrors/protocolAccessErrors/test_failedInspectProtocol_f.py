"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolAccessErrors.failedInspectProtocol import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInspectProtocol_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInspectProtocol

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInspectProtocol
    target = ProtocolTarget()