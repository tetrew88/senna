"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemLifeCycleEvents.operatingSystemRefreshed import *
from tests.commons.commonTargetEventTests_f import *

class Test_operatingSystemRefreshed_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the OperatingSystemRefreshed

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = OperatingSystemRefreshed
    target = OperatingSystemTarget()
