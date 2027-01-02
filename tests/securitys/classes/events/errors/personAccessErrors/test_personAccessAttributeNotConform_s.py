"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessAttributeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAccessAttributeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAccessAttributeNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAccessAttributeNotConform
    target = PersonAccessTarget()
