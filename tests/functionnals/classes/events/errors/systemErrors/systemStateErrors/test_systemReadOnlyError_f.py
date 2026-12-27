"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemStateErrors.systemReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemReadOnlyError
    target = SystemTarget()
