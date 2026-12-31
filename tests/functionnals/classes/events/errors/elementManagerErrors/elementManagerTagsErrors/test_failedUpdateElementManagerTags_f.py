"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerTagsErrors.failedUpdateElementManagerTags import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateElementManagerTags_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateElementManagerTags

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateElementManagerTags
    target = ElementManagerTarget()