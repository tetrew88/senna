"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolTagsErrors.failedRemoveProtocolTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemoveProtocolTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemoveProtocolTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemoveProtocolTag
    target = ProtocolTarget()