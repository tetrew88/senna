"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemError import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemError
    target = SystemTarget()
