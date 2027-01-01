"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busStateEvents.busActivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_busActivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BusActivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BusActivated
    target = BusTarget()
