"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStateErrors.systemComponentActiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemComponentActiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemComponentActiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemComponentActiveError
    target = SystemComponentTarget()
