"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerStateErrors.elementManagerPriorityError import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementManagerPriorityError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementManagerPriorityError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementManagerPriorityError
    target = ElementManagerTarget()