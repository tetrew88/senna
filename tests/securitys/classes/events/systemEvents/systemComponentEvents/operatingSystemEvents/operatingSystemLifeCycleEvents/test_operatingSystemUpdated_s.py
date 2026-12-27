"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemLifeCycleEvents.operatingSystemUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_operatingSystemUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the OperatingSystemUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = OperatingSystemUpdated
    target = OperatingSystemTarget()
