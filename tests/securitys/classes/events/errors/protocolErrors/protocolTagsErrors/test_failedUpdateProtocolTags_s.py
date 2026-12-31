"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolTagsErrors.failedUpdateProtocolTags import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateProtocolTags_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateProtocolTags

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateProtocolTags
    target = ProtocolTarget()