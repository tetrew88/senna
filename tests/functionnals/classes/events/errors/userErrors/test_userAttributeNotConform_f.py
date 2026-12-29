"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_userAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserAttributeNotConform
    target = UserTarget()
