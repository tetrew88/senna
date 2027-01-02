"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personOperationErrors.personAlreadyExists import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAlreadyExists_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAlreadyExists

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAlreadyExists
    target = PersonTarget()
