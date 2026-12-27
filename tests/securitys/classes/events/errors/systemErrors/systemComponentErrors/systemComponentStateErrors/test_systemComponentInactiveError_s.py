"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStateErrors.systemComponentInactiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemComponentInactiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemComponentInactiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemComponentInactiveError
    target = SystemComponentTarget()
