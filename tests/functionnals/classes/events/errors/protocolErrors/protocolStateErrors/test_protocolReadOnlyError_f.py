"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolStateErrors.protocolReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolReadOnlyError
    target = ProtocolTarget()