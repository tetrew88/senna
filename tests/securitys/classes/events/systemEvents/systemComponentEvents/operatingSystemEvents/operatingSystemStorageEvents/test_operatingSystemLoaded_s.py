"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemStorageEvents.operatingSystemLoaded import *
from tests.commons.commonTargetEventTests_s import *

class Test_operatingSystemLoaded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the OperatingSystemLoaded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = OperatingSystemLoaded
    target = OperatingSystemTarget()
