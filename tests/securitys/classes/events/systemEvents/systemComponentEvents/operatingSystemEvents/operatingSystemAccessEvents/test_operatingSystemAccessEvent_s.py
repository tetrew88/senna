"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemAccessEvents.operatingSystemAccessEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_operatingSystemAccessEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the OperatingSystemAccessEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = OperatingSystemAccessEvent
    target = OperatingSystemTarget()
