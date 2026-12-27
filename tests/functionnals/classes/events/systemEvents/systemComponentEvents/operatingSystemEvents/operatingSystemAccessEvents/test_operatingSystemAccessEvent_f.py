"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemAccessEvents.operatingSystemAccessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_operatingSystemAccessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the OperatingSystemAccessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = OperatingSystemAccessEvent
    target = OperatingSystemTarget()
