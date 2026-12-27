"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentAccessErrors.systemComponentAccessDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemComponentAccessDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemComponentAccessDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemComponentAccessDenied
    target = SystemComponentTarget()
