"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemStorageEvents.operatingSystemLoaded import *
from tests.commons.commonTargetEventTests_f import *

class Test_operatingSystemLoaded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the OperatingSystemLoaded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = OperatingSystemLoaded
    target = OperatingSystemTarget()
