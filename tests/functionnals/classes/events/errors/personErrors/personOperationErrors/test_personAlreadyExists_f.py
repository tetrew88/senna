"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personOperationErrors.personAlreadyExists import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAlreadyExists_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAlreadyExists

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAlreadyExists
    target = PersonTarget()
