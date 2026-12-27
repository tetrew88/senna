"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemAccessErrors.systemAccessDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemAccessDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemAccessDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemAccessDenied
    target = SystemTarget()
