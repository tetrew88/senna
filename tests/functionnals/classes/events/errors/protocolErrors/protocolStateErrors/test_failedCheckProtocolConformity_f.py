"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolStateErrors.failedCheckProtocolConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckProtocolConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckProtocolConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckProtocolConformity
    target = ProtocolTarget()