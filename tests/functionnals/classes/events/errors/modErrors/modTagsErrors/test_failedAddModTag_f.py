"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modTagsErrors.failedAddModTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddModTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddModTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddModTag
    target = ModTarget()
