"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerTagsErrors.failedUpdateElementManagerTags import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateElementManagerTags_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateElementManagerTags

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateElementManagerTags
    target = ElementManagerTarget()