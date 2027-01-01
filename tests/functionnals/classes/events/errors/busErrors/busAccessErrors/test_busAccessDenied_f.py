"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busAccessErrors.busAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_busAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BusAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BusAccessDenied
    target = BusTarget()
