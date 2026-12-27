"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStateErrors.systemComponentUnlockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemComponentUnlockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemComponentUnlockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemComponentUnlockedError
    target = SystemComponentTarget()
