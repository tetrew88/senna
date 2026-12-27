"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemLifeCycleEvents.systemTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemTimeToLiveUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemTimeToLiveUpdated
    target = SystemTarget()
