"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessAccessErrors.personAccessAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAccessAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAccessAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAccessAccessDenied
    target = PersonAccessTarget()
