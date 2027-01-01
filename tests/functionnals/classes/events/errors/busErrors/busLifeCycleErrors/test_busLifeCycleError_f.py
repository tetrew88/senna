"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busLifeCycleErrors.busLifeCycleError import *
from tests.commons.commonTargetEventTests_f import *

class Test_busLifeCycleError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BusLifeCycleError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BusLifeCycleError
    target = BusTarget()
