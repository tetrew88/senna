"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personAccessErrors.personAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAccessDenied
    target = PersonTarget()
