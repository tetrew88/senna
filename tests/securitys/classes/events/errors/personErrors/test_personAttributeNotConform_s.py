"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personAttributeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAttributeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAttributeNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAttributeNotConform
    target = PersonTarget()
