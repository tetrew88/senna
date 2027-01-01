"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busStateEvents.busDisabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_busDisabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BusDisabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BusDisabled
    target = BusTarget()
