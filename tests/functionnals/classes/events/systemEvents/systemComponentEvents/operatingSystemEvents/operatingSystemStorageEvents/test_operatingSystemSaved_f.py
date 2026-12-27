"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemStorageEvents.operatingSystemSaved import *
from tests.commons.commonTargetEventTests_f import *

class Test_operatingSystemSaved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the OperatingSystemSaved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = OperatingSystemSaved
    target = OperatingSystemTarget()
