"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentTagsErrors.failedUpdateSystemComponentTags import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateSystemComponentTags_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateSystemComponentTags

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateSystemComponentTags
    target = SystemComponentTarget()
