"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolTagsErrors.failedAddProtocolTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddProtocolTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddProtocolTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddProtocolTag
    target = ProtocolTarget()