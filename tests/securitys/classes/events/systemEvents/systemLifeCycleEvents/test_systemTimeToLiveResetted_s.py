"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemLifeCycleEvents.systemTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemTimeToLiveResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemTimeToLiveResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemTimeToLiveResetted
    target = SystemTarget()
