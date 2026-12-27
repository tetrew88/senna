"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolTagsErrors.failedRemoveToolTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemoveToolTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemoveToolTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemoveToolTag
    target = ToolTarget()
