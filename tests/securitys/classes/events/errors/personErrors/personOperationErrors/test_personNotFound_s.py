"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personOperationErrors.personNotFound import *
from tests.commons.commonTargetEventTests_s import *

class Test_personNotFound_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonNotFound

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonNotFound
    target = PersonTarget()
