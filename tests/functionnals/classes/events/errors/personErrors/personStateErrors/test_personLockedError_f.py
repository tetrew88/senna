"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personStateErrors.personLockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_personLockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonLockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonLockedError
    target = PersonTarget()
