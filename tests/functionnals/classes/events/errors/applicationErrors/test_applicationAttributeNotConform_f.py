"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationAttributeNotConform
    target = ApplicationTarget()
