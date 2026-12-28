"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationTagsErrors.applicationTagsError import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationTagsError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationTagsError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationTagsError
    target = ApplicationTarget()
