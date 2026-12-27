"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemLifeCycleEvents.systemTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemTimeToLiveResetted
    target = SystemTarget()
