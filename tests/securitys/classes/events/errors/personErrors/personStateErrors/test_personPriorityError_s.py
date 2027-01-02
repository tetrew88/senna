"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personStateErrors.personPriorityError import *
from tests.commons.commonTargetEventTests_s import *

class Test_personPriorityError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonPriorityError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonPriorityError
    target = PersonTarget()
