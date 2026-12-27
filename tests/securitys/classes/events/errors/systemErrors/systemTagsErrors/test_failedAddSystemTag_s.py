"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemTagsErrors.failedAddSystemTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddSystemTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddSystemTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddSystemTag
    target = SystemTarget()
