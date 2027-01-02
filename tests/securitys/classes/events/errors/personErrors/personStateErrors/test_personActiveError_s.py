"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personStateErrors.personActiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_personActiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonActiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonActiveError
    target = PersonTarget()
