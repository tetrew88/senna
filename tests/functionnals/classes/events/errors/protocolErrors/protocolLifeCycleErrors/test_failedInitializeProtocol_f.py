"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolLifeCycleErrors.failedInitializeProtocol import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInitializeProtocol_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInitializeProtocol

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInitializeProtocol
    target = ProtocolTarget()