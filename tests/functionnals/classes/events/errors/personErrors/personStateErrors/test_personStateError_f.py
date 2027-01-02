"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personStateErrors.personStateError import *
from tests.commons.commonTargetEventTests_f import *

class Test_personStateError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonStateError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonStateError
    target = PersonTarget()
