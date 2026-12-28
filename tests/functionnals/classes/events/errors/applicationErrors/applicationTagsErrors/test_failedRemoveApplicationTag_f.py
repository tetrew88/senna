"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationTagsErrors.failedRemoveApplicationTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemoveApplicationTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemoveApplicationTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemoveApplicationTag
    target = ApplicationTarget()
