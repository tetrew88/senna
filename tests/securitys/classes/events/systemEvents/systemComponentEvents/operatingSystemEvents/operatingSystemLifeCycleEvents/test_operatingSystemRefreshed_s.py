"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemLifeCycleEvents.operatingSystemRefreshed import *
from tests.commons.commonTargetEventTests_s import *

class Test_operatingSystemRefreshed_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the OperatingSystemRefreshed

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = OperatingSystemRefreshed
    target = OperatingSystemTarget()
