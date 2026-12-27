"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemLifeCycleEvents.systemTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemTimeToLiveUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemTimeToLiveUpdated
    target = SystemTarget()
