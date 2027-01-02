"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personError import *
from tests.commons.commonTargetEventTests_f import *

class Test_personError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonError
    target = PersonTarget()
