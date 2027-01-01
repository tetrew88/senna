"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busLifeCycleEvents.busTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_busTimeToLiveUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BusTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BusTimeToLiveUpdated
    target = BusTarget()
