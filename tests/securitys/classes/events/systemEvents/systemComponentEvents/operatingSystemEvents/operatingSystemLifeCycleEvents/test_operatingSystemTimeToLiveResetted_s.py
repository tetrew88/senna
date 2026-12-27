"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemLifeCycleEvents.operatingSystemTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_operatingSystemTimeToLiveResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the OperatingSystemTimeToLiveResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = OperatingSystemTimeToLiveResetted
    target = OperatingSystemTarget()
