"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personTagsErrors.failedAddPersonTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddPersonTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddPersonTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddPersonTag
    target = PersonTarget()
