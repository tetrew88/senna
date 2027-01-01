"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busLifeCycleEvents.busCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_busCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BusCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BusCreated
    target = BusTarget()
