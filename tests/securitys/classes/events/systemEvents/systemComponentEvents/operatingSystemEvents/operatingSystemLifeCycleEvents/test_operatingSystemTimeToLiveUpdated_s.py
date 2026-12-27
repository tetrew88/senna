"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemLifeCycleEvents.operatingSystemTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_operatingSystemTimeToLiveUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the OperatingSystemTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = OperatingSystemTimeToLiveUpdated
    target = OperatingSystemTarget()
