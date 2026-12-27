"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentAccessErrors.systemComponentAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemComponentAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemComponentAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemComponentAccessDenied
    target = SystemComponentTarget()
