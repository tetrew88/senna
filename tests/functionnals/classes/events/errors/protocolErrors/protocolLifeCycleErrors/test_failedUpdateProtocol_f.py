"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolLifeCycleErrors.failedUpdateProtocol import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateProtocol_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateProtocol

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateProtocol
    target = ProtocolTarget()