"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personOperationErrors.personOperationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_personOperationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonOperationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonOperationError
    target = PersonTarget()
