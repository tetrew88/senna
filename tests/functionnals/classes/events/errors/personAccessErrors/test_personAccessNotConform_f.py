"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAccessNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAccessNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAccessNotConform
    target = PersonAccessTarget()
