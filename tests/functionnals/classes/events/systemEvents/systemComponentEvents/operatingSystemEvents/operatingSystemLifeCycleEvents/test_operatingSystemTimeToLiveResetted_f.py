"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemLifeCycleEvents.operatingSystemTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_operatingSystemTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the OperatingSystemTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = OperatingSystemTimeToLiveResetted
    target = OperatingSystemTarget()
