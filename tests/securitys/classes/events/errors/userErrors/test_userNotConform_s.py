"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_userNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserNotConform
    target = UserTarget()
