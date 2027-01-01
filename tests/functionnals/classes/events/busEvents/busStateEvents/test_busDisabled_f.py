"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busStateEvents.busDisabled import *
from tests.commons.commonTargetEventTests_f import *

class Test_busDisabled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BusDisabled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BusDisabled
    target = BusTarget()
