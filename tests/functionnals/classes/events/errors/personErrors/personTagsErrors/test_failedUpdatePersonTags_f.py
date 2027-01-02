"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personTagsErrors.failedUpdatePersonTags import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdatePersonTags_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdatePersonTags

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdatePersonTags
    target = PersonTarget()
