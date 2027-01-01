"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busLifeCycleErrors.busExpiredError import *
from tests.commons.commonTargetEventTests_s import *

class Test_busExpiredError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BusExpiredError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BusExpiredError
    target = BusTarget()
