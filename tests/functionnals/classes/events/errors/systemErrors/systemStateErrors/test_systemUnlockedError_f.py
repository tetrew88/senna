"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemStateErrors.systemUnlockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemUnlockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemUnlockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemUnlockedError
    target = SystemTarget()
