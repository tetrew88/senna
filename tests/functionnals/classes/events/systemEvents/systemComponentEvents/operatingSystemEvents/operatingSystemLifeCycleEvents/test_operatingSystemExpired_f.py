"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemLifeCycleEvents.operatingSystemExpired import *
from tests.commons.commonTargetEventTests_f import *

class Test_operatingSystemExpired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the OperatingSystemExpired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = OperatingSystemExpired
    target = OperatingSystemTarget()
