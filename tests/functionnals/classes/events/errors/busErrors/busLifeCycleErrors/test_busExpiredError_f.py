"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busLifeCycleErrors.busExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_busExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BusExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BusExpiredError
    target = BusTarget()
