"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemStateEvents.operatingSystemStateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_operatingSystemStateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the OperatingSystemStateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = OperatingSystemStateEvent
    target = OperatingSystemTarget()
