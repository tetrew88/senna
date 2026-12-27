"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolTagsErrors.failedRemoveToolTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveToolTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveToolTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveToolTag
    target = ToolTarget()
