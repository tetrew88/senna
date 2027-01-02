"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personTagsErrors.personTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_personTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonTagsError
    target = PersonTarget()
