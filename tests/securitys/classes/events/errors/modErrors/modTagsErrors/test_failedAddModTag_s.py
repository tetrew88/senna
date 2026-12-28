"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modTagsErrors.failedAddModTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddModTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddModTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddModTag
    target = ModTarget()
