"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemStateErrors.systemReadOnlyError import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemReadOnlyError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemReadOnlyError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemReadOnlyError
    target = SystemTarget()
