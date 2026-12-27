"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemAccessErrors.systemAccessError import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemAccessError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemAccessError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemAccessError
    target = SystemTarget()
