"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolTagsErrors.failedUpdateToolTags import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateToolTags_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateToolTags

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateToolTags
    target = ToolTarget()
