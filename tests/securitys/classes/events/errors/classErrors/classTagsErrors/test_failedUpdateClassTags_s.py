"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classTagsErrors.failedUpdateClassTags import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateClassTags_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateClassTags

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateClassTags
    target = MainClassTarget()
