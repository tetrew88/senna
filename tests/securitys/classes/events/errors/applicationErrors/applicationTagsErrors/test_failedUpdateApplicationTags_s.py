"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationTagsErrors.failedUpdateApplicationTags import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateApplicationTags_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateApplicationTags

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateApplicationTags
    target = ApplicationTarget()
