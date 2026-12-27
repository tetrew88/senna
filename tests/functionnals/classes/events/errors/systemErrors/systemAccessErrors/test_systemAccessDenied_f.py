"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemAccessErrors.systemAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemAccessDenied
    target = SystemTarget()
