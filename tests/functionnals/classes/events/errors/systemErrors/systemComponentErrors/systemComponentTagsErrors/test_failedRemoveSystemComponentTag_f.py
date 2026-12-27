"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentTagsErrors.failedRemoveSystemComponentTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemoveSystemComponentTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemoveSystemComponentTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemoveSystemComponentTag
    target = SystemComponentTarget()
