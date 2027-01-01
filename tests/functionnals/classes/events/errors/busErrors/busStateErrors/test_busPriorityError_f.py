"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busStateErrors.busPriorityError import *
from tests.commons.commonTargetEventTests_f import *

class Test_busPriorityError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BusPriorityError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BusPriorityError
    target = BusTarget()
