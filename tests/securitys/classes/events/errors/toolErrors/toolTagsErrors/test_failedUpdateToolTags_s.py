"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolTagsErrors.failedUpdateToolTags import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateToolTags_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateToolTags

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateToolTags
    target = ToolTarget()
