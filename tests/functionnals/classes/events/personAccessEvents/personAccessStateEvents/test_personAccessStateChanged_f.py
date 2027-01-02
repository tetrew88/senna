"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessStateEvents.personAccessStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAccessStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAccessStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAccessStateChanged
    target = PersonAccessTarget()
