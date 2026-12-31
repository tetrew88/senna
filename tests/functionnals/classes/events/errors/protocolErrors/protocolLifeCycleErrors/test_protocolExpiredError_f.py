"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolLifeCycleErrors.protocolExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolExpiredError
    target = ProtocolTarget()