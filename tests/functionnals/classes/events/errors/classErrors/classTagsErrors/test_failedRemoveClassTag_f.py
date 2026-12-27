"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classTagsErrors.failedRemoveClassTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemoveClassTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemoveClassTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemoveClassTag
    target = MainClassTarget()
