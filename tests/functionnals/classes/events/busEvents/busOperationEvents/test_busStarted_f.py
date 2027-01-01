"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busOperationEvents.busStarted import *
from tests.commons.commonTargetEventTests_f import *

class Test_busStarted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BusStarted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BusStarted
    target = BusTarget()
