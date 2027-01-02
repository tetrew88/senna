"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personAccessEvents.personInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_personInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonInspected
    target = PersonTarget()
