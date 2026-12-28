"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modTagsErrors.failedUpdateModTags import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateModTags_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateModTags

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateModTags
    target = ModTarget()
