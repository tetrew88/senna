"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personStateErrors.personLockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_personLockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonLockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonLockedError
    target = PersonTarget()
