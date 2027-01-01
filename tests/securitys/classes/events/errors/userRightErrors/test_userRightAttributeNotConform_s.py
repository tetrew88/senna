"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightAttributeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_userRightAttributeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserRightAttributeNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserRightAttributeNotConform
    target = UserRightTarget()
