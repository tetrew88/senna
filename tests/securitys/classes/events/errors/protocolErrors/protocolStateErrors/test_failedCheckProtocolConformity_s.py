"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolStateErrors.failedCheckProtocolConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckProtocolConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckProtocolConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckProtocolConformity
    target = ProtocolTarget()