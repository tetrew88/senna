"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busLifeCycleEvents.busTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_busTimeToLiveResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BusTimeToLiveResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BusTimeToLiveResetted
    target = BusTarget()
