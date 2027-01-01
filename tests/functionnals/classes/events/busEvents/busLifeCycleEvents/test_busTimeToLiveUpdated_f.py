"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busLifeCycleEvents.busTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_busTimeToLiveUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BusTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BusTimeToLiveUpdated
    target = BusTarget()
