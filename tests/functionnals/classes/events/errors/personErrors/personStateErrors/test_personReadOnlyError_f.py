"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personStateErrors.personReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_personReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonReadOnlyError
    target = PersonTarget()
