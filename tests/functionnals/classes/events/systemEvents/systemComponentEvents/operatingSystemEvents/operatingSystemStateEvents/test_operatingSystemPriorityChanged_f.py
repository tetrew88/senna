"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemStateEvents.operatingSystemPriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_operatingSystemPriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the OperatingSystemPriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = OperatingSystemPriorityChanged
    target = OperatingSystemTarget()
