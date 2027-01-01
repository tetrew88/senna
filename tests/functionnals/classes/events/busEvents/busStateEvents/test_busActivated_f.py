"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busStateEvents.busActivated import *
from tests.commons.commonTargetEventTests_f import *

class Test_busActivated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BusActivated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BusActivated
    target = BusTarget()
