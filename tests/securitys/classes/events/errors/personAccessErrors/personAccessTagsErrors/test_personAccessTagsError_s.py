"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessTagsErrors.personAccessTagsError import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAccessTagsError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAccessTagsError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAccessTagsError
    target = PersonAccessTarget()
