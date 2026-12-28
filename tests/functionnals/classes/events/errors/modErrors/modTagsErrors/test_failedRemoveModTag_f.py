"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modTagsErrors.failedRemoveModTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemoveModTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemoveModTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemoveModTag
    target = ModTarget()
