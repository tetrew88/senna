"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userAttributeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_userAttributeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserAttributeNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserAttributeNotConform
    target = UserTarget()
