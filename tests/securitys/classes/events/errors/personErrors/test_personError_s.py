"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personError import *
from tests.commons.commonTargetEventTests_s import *

class Test_personError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonError
    target = PersonTarget()
