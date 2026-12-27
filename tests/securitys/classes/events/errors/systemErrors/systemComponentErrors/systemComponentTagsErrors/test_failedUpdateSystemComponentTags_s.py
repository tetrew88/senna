"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentTagsErrors.failedUpdateSystemComponentTags import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateSystemComponentTags_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateSystemComponentTags

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateSystemComponentTags
    target = SystemComponentTarget()
