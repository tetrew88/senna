"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessStateEvents.personAccessPriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAccessPriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAccessPriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAccessPriorityChanged
    target = PersonAccessTarget()
