"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemStateErrors.systemInactiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemInactiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemInactiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemInactiveError
    target = SystemTarget()
