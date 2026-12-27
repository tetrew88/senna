"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentTagsErrors.failedAddSystemComponentTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddSystemComponentTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddSystemComponentTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddSystemComponentTag
    target = SystemComponentTarget()
