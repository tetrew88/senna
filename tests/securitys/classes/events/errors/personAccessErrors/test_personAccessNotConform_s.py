"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAccessNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAccessNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAccessNotConform
    target = PersonAccessTarget()
