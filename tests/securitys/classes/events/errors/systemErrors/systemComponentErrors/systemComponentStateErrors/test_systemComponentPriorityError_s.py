"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStateErrors.systemComponentPriorityError import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemComponentPriorityError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemComponentPriorityError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemComponentPriorityError
    target = SystemComponentTarget()
