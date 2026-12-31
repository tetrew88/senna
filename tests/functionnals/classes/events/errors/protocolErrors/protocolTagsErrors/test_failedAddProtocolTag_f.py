"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolTagsErrors.failedAddProtocolTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddProtocolTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddProtocolTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddProtocolTag
    target = ProtocolTarget()