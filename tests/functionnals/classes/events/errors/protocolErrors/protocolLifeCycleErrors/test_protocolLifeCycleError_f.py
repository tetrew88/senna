"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolLifeCycleErrors.protocolLifeCycleError import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolLifeCycleError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolLifeCycleError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolLifeCycleError
    target = ProtocolTarget()