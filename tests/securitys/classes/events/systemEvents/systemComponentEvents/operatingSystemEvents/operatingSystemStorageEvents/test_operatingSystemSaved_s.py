"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemStorageEvents.operatingSystemSaved import *
from tests.commons.commonTargetEventTests_s import *

class Test_operatingSystemSaved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the OperatingSystemSaved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = OperatingSystemSaved
    target = OperatingSystemTarget()
