"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busAccessErrors.busAccessDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_busAccessDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BusAccessDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BusAccessDenied
    target = BusTarget()
