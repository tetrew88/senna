"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolTagsErrors.failedRemoveProtocolTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveProtocolTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveProtocolTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveProtocolTag
    target = ProtocolTarget()