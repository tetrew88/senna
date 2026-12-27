"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemStorageEvents.operatingSystemRegistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_operatingSystemRegistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the OperatingSystemRegistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = OperatingSystemRegistered
    target = OperatingSystemTarget()
