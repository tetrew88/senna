"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileTagsErrors.failedRemoveFileTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemoveFileTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemoveFileTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemoveFileTag
    target = FileTarget()
