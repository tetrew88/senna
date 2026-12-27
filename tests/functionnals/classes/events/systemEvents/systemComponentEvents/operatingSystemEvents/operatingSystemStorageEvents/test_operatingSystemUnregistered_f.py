"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemStorageEvents.operatingSystemUnregistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_operatingSystemUnregistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the OperatingSystemUnregistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = OperatingSystemUnregistered
    target = OperatingSystemTarget()
