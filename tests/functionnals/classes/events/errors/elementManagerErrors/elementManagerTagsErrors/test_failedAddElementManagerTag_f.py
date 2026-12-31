"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerTagsErrors.failedAddElementManagerTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddElementManagerTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddElementManagerTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddElementManagerTag
    target = ElementManagerTarget()