"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentAccessErrors.systemComponentAccessError import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemComponentAccessError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemComponentAccessError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemComponentAccessError
    target = SystemComponentTarget()
