"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classTagsErrors.failedAddClassTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddClassTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddClassTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddClassTag
    target = MainClassTarget()
