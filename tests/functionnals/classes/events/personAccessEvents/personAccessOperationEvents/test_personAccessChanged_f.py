"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessOperationEvents.personAccessChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAccessChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAccessChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAccessChanged
    target = PersonAccessTarget()
