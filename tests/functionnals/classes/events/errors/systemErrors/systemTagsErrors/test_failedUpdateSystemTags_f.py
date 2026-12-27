"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemTagsErrors.failedUpdateSystemTags import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateSystemTags_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateSystemTags

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateSystemTags
    target = SystemTarget()
