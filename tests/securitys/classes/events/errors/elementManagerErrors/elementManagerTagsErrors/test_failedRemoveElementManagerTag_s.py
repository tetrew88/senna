"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerTagsErrors.failedRemoveElementManagerTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveElementManagerTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveElementManagerTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveElementManagerTag
    target = ElementManagerTarget()