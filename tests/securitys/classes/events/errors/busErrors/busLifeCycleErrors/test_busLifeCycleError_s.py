"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busLifeCycleErrors.busLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_busLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BusLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BusLifeCycleError
    target = BusTarget()
