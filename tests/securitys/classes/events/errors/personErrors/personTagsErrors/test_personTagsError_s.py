"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personTagsErrors.personTagsError import *
from tests.commons.commonTargetEventTests_s import *

class Test_personTagsError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonTagsError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonTagsError
    target = PersonTarget()
