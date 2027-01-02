"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessAccessEvents.personAccessInspected import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAccessInspected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAccessInspected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAccessInspected
    target = PersonAccessTarget()
