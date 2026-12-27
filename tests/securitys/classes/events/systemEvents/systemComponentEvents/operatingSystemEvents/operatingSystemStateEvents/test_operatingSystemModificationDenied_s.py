"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemStateEvents.operatingSystemModificationDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_operatingSystemModificationDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the OperatingSystemModificationDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = OperatingSystemModificationDenied
    target = OperatingSystemTarget()
