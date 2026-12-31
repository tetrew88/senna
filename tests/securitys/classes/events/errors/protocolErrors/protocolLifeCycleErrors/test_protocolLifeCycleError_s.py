"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolLifeCycleErrors.protocolLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolLifeCycleError
    target = ProtocolTarget()