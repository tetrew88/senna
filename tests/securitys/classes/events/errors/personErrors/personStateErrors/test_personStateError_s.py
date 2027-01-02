"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personStateErrors.personStateError import *
from tests.commons.commonTargetEventTests_s import *

class Test_personStateError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonStateError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonStateError
    target = PersonTarget()
