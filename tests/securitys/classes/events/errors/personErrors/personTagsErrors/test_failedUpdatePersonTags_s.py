"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personTagsErrors.failedUpdatePersonTags import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdatePersonTags_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdatePersonTags

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdatePersonTags
    target = PersonTarget()
