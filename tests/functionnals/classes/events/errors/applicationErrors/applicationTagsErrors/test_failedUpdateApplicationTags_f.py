"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationTagsErrors.failedUpdateApplicationTags import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateApplicationTags_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateApplicationTags

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateApplicationTags
    target = ApplicationTarget()
