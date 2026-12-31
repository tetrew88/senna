"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerTagsErrors.failedAddElementManagerTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddElementManagerTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddElementManagerTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddElementManagerTag
    target = ElementManagerTarget()