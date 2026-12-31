"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolLifeCycleErrors.failedCloneProtocol import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCloneProtocol_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCloneProtocol

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCloneProtocol
    target = ProtocolTarget()