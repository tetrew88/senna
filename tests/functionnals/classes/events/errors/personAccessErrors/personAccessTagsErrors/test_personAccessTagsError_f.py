"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessTagsErrors.personAccessTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAccessTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAccessTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAccessTagsError
    target = PersonAccessTarget()
