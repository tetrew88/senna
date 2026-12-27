"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classTagsErrors.failedRemoveClassTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveClassTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveClassTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveClassTag
    target = MainClassTarget()
