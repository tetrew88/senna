"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busStateErrors.busPriorityError import *
from tests.commons.commonTargetEventTests_s import *

class Test_busPriorityError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BusPriorityError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BusPriorityError
    target = BusTarget()
