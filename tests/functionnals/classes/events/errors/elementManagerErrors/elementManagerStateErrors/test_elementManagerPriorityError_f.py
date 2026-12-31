"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerStateErrors.elementManagerPriorityError import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementManagerPriorityError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementManagerPriorityError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementManagerPriorityError
    target = ElementManagerTarget()