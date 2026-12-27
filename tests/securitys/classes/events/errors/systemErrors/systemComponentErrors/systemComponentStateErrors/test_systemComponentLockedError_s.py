"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStateErrors.systemComponentLockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemComponentLockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemComponentLockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemComponentLockedError
    target = SystemComponentTarget()
