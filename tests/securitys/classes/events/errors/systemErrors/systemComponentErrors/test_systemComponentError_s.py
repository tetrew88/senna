"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentError import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemComponentError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemComponentError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemComponentError
    target = SystemComponentTarget()
