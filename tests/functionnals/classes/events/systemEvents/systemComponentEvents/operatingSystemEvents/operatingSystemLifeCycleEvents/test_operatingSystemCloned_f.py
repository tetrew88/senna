"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemLifeCycleEvents.operatingSystemCloned import *
from tests.commons.commonTargetEventTests_f import *

class Test_operatingSystemCloned_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the OperatingSystemCloned

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = OperatingSystemCloned
    target = OperatingSystemTarget()
