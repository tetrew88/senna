"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolTagsErrors.failedAddToolTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddToolTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddToolTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddToolTag
    target = ToolTarget()
