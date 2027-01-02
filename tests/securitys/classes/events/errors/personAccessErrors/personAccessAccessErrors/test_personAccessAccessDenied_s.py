"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessAccessErrors.personAccessAccessDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAccessAccessDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAccessAccessDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAccessAccessDenied
    target = PersonAccessTarget()
