"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busLifeCycleEvents.busUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_busUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BusUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BusUpdated
    target = BusTarget()
