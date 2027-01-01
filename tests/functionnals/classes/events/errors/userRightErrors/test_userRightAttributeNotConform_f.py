"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_userRightAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserRightAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserRightAttributeNotConform
    target = UserRightTarget()
