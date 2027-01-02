"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personStateErrors.personReadOnlyError import *
from tests.commons.commonTargetEventTests_s import *

class Test_personReadOnlyError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonReadOnlyError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonReadOnlyError
    target = PersonTarget()
