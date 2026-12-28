"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationAttributeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationAttributeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationAttributeNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationAttributeNotConform
    target = ApplicationTarget()
