"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolStateErrors.protocolReadOnlyError import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolReadOnlyError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolReadOnlyError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolReadOnlyError
    target = ProtocolTarget()