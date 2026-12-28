"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationTagsErrors.applicationTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationTagsError
    target = ApplicationTarget()
