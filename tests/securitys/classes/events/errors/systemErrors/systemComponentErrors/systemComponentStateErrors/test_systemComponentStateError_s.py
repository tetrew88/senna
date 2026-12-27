"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStateErrors.systemComponentStateError import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemComponentStateError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemComponentStateError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemComponentStateError
    target = SystemComponentTarget()
