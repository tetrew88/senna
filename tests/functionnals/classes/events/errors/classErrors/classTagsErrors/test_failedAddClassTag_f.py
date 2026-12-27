"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classTagsErrors.failedAddClassTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddClassTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddClassTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddClassTag
    target = MainClassTarget()
