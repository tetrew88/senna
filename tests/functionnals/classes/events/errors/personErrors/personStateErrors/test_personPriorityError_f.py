"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personStateErrors.personPriorityError import *
from tests.commons.commonTargetEventTests_f import *

class Test_personPriorityError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonPriorityError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonPriorityError
    target = PersonTarget()
