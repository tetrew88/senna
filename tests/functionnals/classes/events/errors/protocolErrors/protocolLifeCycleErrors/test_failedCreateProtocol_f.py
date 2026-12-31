"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolLifeCycleErrors.failedCreateProtocol import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreateProtocol_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreateProtocol

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreateProtocol
    target = ProtocolTarget()