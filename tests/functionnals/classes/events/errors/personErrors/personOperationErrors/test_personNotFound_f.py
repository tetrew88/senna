"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personOperationErrors.personNotFound import *
from tests.commons.commonTargetEventTests_f import *

class Test_personNotFound_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonNotFound

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonNotFound
    target = PersonTarget()
