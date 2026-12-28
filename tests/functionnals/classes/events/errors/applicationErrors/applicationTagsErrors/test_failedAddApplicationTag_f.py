"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationTagsErrors.failedAddApplicationTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddApplicationTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddApplicationTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddApplicationTag
    target = ApplicationTarget()
