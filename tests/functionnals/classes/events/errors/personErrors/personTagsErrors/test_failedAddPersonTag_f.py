"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personTagsErrors.failedAddPersonTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddPersonTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddPersonTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddPersonTag
    target = PersonTarget()
