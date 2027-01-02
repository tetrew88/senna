"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personStateErrors.personInactiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_personInactiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonInactiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonInactiveError
    target = PersonTarget()
