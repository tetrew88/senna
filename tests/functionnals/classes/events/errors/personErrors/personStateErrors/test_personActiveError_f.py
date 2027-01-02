"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personStateErrors.personActiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_personActiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonActiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonActiveError
    target = PersonTarget()
