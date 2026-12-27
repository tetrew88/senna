"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classTagsErrors.failedUpdateClassTags import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateClassTags_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateClassTags

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateClassTags
    target = MainClassTarget()
