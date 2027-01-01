"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busLifeCycleEvents.busTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_busTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BusTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BusTimeToLiveResetted
    target = BusTarget()
