"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemStateEvents.operatingSystemActivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_operatingSystemActivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the OperatingSystemActivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = OperatingSystemActivated
    target = OperatingSystemTarget()
