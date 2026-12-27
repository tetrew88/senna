"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemLifeCycleEvents.operatingSystemCreated import *
from tests.commons.commonTargetEventTests_s import *

class Test_operatingSystemCreated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the OperatingSystemCreated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = OperatingSystemCreated
    target = OperatingSystemTarget()
