"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemLifeCycleEvents.operatingSystemTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_operatingSystemTimeToLiveUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the OperatingSystemTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = OperatingSystemTimeToLiveUpdated
    target = OperatingSystemTarget()
