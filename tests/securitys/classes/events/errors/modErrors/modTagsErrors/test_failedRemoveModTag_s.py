"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modTagsErrors.failedRemoveModTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveModTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveModTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveModTag
    target = ModTarget()
