"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolTagsErrors.failedUpdateProtocolTags import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateProtocolTags_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateProtocolTags

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateProtocolTags
    target = ProtocolTarget()