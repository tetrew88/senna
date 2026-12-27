"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemStateErrors.systemPriorityError import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemPriorityError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemPriorityError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemPriorityError
    target = SystemTarget()
