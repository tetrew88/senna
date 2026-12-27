"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemLifeCycleEvents.operatingSystemInitialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_operatingSystemInitialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the OperatingSystemInitialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = OperatingSystemInitialized
    target = OperatingSystemTarget()
