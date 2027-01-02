"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personAccessEvents.personInspected import *
from tests.commons.commonTargetEventTests_s import *

class Test_personInspected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonInspected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonInspected
    target = PersonTarget()
