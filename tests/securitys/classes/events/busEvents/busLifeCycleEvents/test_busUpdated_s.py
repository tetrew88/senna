"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busLifeCycleEvents.busUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_busUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BusUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BusUpdated
    target = BusTarget()
