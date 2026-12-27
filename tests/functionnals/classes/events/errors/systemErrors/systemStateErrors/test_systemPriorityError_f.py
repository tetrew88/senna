"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemStateErrors.systemPriorityError import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemPriorityError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemPriorityError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemPriorityError
    target = SystemTarget()
