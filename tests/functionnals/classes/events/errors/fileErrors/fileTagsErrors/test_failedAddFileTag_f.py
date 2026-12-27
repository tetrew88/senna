"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileTagsErrors.failedAddFileTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddFileTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddFileTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddFileTag
    target = FileTarget()
