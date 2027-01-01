"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_userRightNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserRightNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserRightNotConform
    target = UserRightTarget()
