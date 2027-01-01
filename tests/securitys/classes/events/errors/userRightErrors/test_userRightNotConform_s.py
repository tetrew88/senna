"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_userRightNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserRightNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserRightNotConform
    target = UserRightTarget()
