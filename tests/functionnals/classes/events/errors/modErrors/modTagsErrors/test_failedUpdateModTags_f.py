"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modTagsErrors.failedUpdateModTags import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateModTags_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateModTags

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateModTags
    target = ModTarget()
