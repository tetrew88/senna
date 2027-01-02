"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personAccessErrors.personAccessDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAccessDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAccessDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAccessDenied
    target = PersonTarget()
