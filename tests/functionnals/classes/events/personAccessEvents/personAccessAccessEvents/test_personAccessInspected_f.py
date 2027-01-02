"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessAccessEvents.personAccessInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAccessInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAccessInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAccessInspected
    target = PersonAccessTarget()
